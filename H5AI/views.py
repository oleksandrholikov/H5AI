from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404, FileResponse
import os
from dotenv import load_dotenv
from datetime import datetime
import urllib.parse
from collections import deque
import mimetypes
from dotenv import load_dotenv 
import json
from pathlib import Path




# get default value of f tree parameter: parent = f'/home/{my_session}'

load_dotenv()
my_session = os.getenv('MY_SESSION') # from .env, MY_SESSION

load_dotenv()

my_session = os.getenv('MY_SESSION')

#INFO about tags

BASE_DIR = Path(__file__).resolve().parent.parent
JSON_FILE = BASE_DIR / 'H5AI' / 'data' / 'tags.json'

tags = {
    'documentation':'blue',
    'important': 'red',
    'perconal': 'green',
    'style': 'purple',
    'help': 'yellow',
}

extension = {
    'png': 'icons/icons-png.png',
    'img': 'icons/icons-img.png',
    'txt': 'icons/icons-txt.png',
    'html': 'icons/icons-html.png',
    'css': 'icons/icons-css.png',
    'js': 'icons/icons-js.png',
    'md': 'icons/icons-md.png',
    'py': 'icons/icons-py.png',
    'pdf':'icons/icons-pdf.png',
    'json': 'icons/icons-json.png',
    'dir': 'icons/icons-folder.png',
    'file': 'icons/icons-file.png'
}

media_exts = {'pdf', 'png', 'jpeg', 'jpg', 'gif', 'svg'}


# Create your views here.
os.chdir("/home")
current_cwd = os.getcwd()

global_history = deque([],maxlen=10)
index: int = None

# Get tags/ add tags/ delete tags

def load_tags():
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_tags (data):
    with open(JSON_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def add_tags(file_path, new_tags):
    data = load_tags()
    current_tags = data.get(file_path, [])
    combined_tags = list(dict.fromkeys(current_tags + new_tags))[:3]
    data[file_path] = combined_tags
    save_tags(data)
    print(f"The tags {combined_tags} have been added to {file_path}")

def remove_tags (file_path, tags_to_remove):
    print(f"remove -")
    data = load_tags()
    print(f"data: {data}")
    if file_path not in data:
        print(f"The file {file_path} wasn't found")
        return
    if tags_to_remove not in data[file_path]:
        print(f"The tags {tags_to_remove} wasn't found")
        return
    data[file_path].remove(tags_to_remove)
    
    if not data[file_path]:
        del data[file_path]
    
    save_tags(data)
    print(f"The tags {tags_to_remove} have been removed from {file_path}")




def tree(menu = [], parent = f'/home/{my_session}'):
    # if menu is None:
    #     menu = []
    if os.path.exists(parent) and os.path.isdir(parent):
        folders = os.listdir(parent)
        for folder in folders:
            folder_path = os.path.join(parent, folder)
            if not folder.startswith(".") and folder != 'node_modules' and os.path.isdir(folder_path):
                # print(folder_path)
                try:
                    children = []
                    tree(children, folder_path)
                    item = {
                        'name': folder,
                        'link': folder_path.lstrip(current_cwd),
                    }
                    if len(children): 
                        item['children'] = children
                        # print(children)
                        # item['children_length'] = len(children)
                    menu.append(item)
                except (FileNotFoundError, PermissionError):
                    continue
            else:
                continue
        return menu

menu = tree()

def get_path(full_path):
    dirs = full_path.lstrip('/').split('/')
    dir_path = {}
    href = "../"
    for i in range(len(dirs)):
        if len(dirs) > 2:
            dir_path[dirs[i]] = href * (len(dirs)-2 - i) if i < (len(dirs)-2) else "./"
        else:
            dir_path[dirs[i]] = href * (len(dirs) - i)
    # print(dir_path) 
    return dir_path
   

def get_file_info(path, item, item_path):
    is_dir = os.path.isdir(item_path)
    ext = os.path.splitext(item)[1][1:].lower() if not is_dir else ''
    # print(ext)

    file = {
        'name': item,
        'size': os.path.getsize(item_path),
        'modified': datetime.fromtimestamp(os.path.getmtime(item_path)),
        'type': is_dir,
        'extension': ext.upper(),
    }

    if is_dir:
        file['icon'] = extension['dir']
        file['href'] = f"/{item_path.lstrip(current_cwd)}?move=new"
        file['target'] = ''
    elif ext in media_exts:
        file['icon'] = extension['img']
        file['href'] = f"/media/{path}/{item}"
        file['target'] = '_blank'
    else:
        file['icon'] = extension[ext] if ext in extension else extension['file']
        file['href'] = f"/file/{path}/{item}"
        file['target'] = ''
    
    rel_path = os.path.normpath(os.path.join(path,item))
    file['tags']=load_tags().get(rel_path, [])

    return file

def get_recursive_items(path = "", contains = "", results = [], curpath = ""):
    
    current_dirpath = curpath
    # print(f"curpath = {current_dirpath}")
    if os.path.exists(path) and os.path.isdir(path):        
        items = os.listdir(path)
        for item in items: 
            if item.find(".") != 0 and item != 'node_modules':
                item_path = os.path.join(path, item)

                try:
                    if os.path.isdir(item_path):
                        # print(item_path)
                        get_recursive_items(item_path, contains, results, current_dirpath)
                    if item.casefold().find(contains.strip().casefold()) != -1:
                        parent_dir = os.path.dirname(item_path)
                        relpath = os.path.relpath(parent_dir, current_dirpath)
                        # print(relpath)
                        file_info = get_file_info(path, item, item_path)
                        file_info['rel_dirname'] = relpath if relpath != '.' else ''
                        # print(file_info)

                        results.append(file_info)
                    else:
                        continue
                except (FileNotFoundError, PermissionError):
                    continue
            else:
                continue
        return results


# def renderResultsHTML(request, path="", results=None):
#     try:
#         if request.method == "GET" and path:

#             full_path = os.path.abspath(path)

#             print(f"path est {path} => os.path.abspath(path) retourne {full_path}")
#             print(request.build_absolute_uri())

#             current_dir = os.path.basename(full_path)
#             dir_paths = get_path(full_path)
#             # current_dir_path = request.get_full_path(current_dir)
#             # print(current_dir_path)

#             # parent_path = os.path.dirname(full_path.rstrip("/")) if path else ""
#             sort_by = request.GET.get('sort', 'name')
#             order = request.GET.get('order', 'asc')
#             move_history = request.GET.get('move')

#             global global_history
#             global index
#             prev_path = None
#             next_path = None

#             if len(list(global_history)) == 0 or (move_history == 'new' and list(global_history)[0] != path):
#                 if path == '':
#                     path = '/home'
#             global_history.appendleft(path)
#             index =1
        
#             if len(list(global_history)) == 2:
#                 index = 1
#                 try:
#                     prev_path = list(global_history)[index]
#                 except IndexError:
#                     pass
#             elif len(list(global_history)) == 1:
#                 index = None
            
#             # if prev or next:


#             if move_history == 'prev':
#                 index += 1
#             elif move_history == 'next':
#                 index -= 1
            


#             if index is not None:
#                 try:
#                     prev_path = list(global_history)[index]
#                 except IndexError:
#                     prev_path = None
#                 try:
#                     if index >= 2: 
#                         next_path = list(global_history)[index-2]
#                 except IndexError:
#                     next_path = None

#             if os.path.exists(full_path):

#                 if path.find(".") == 0 or path.find("/.") != -1:
#                     # print(f"{path} est un fichier ou dossier caché")
#                     return HttpResponse(f"{path} est un fichier ou dossier caché")
#                 else:
#                     if os.path.isdir(full_path):

#                         contains = request.GET.get('contains')
#                         if contains:
#                             results = get_recursive_items(path, contains, [], full_path)

#                             reverse = order == 'desc'
#                             if sort_by == 'name':
#                                 results.sort(key=lambda item:item['name'].lower(), reverse=reverse)
#                             elif sort_by == 'size':
#                                 results.sort(key=lambda item:item['size'], reverse=reverse)
#                             elif sort_by == 'modified':
#                                 results.sort(key=lambda item:item['modified'], reverse=reverse)
                                
                            
#                             return render(request, 'explorer.html', {
#                                 'items': results if len(results) else [],
#                                 'dir_path': dir_paths.items(),
#                                 # 'parent_path': parent_path,
#                                 'prev_path': prev_path,
#                                 'next_path': next_path,
#                                 'tree': menu,
#                                 'contains': contains,
#                                 'sort_by': sort_by,
#                                 'order': order,
#                                 'path': path,
#                                 'tags': tags
#                             })
                            
#                         # print(current_cwd)
#                         return HttpResponse("Nous n'avons pas compris votre recherche")
#                     else:
#                         return HttpResponse(f"{current_dir} n'est pas un dossier")
#         else:
#             return HttpResponse(f"{current_dir} n'existe pas")
#     except FileNotFoundError:
#         print(f"Dossier non trouvé : {path}")
#         raise Http404(f"Fichier non trouvé : {path}")


def renderHTML(request, path=""):
    try:
        full_path = os.path.abspath(path)
        print(f"path est {path} => os.path.abspath(path) retourne {full_path}")

        current_dir = os.path.basename(full_path)
        # parent_path = os.path.dirname(full_path.rstrip("/")) if path else ""
        sort_by = request.GET.get('sort', 'name')
        order = request.GET.get('order', 'asc')
        move_history = request.GET.get('move')

        global global_history
        global index
        prev_path = None
        next_path = None
        # print(f"print path: {path}")
        


        if len(list(global_history)) == 0 or (move_history == 'new' and list(global_history)[0] != path):
            if path == '':
                path = '/home'
            global_history.appendleft(path)
            index =1
        
        if len(list(global_history)) == 2:
            index = 1
            try:
                prev_path = list(global_history)[index]
            except IndexError:
                pass
        elif len(list(global_history)) == 1:
            index = None
        
        # if prev or next:


        if move_history == 'prev':
            index += 1
        elif move_history == 'next':
            index -= 1
        


        if index is not None:
            try:
                prev_path = list(global_history)[index]
            except IndexError:
                prev_path = None
            try:
                if index >= 2: 
                    next_path = list(global_history)[index-2]
            except IndexError:
                next_path = None
        
        # print('prev_path: ', prev_path)
        # print('next_path: ', next_path)
        # print('global_history', list(global_history))   
        # print("index:", index)         
        
        if os.path.exists(full_path):

            if path.find(".") == 0 or path.find("/.") != -1:
                # print(f"{path} est un fichier ou dossier caché")
                return HttpResponse(f"{path} is a hidden file or folder")
            else:
                if os.path.isdir(full_path):

                    results = []
                    contains = ''
                    if request.method == "GET" and request.GET.get('contains'):
                        contains = request.GET.get('contains')
                        if contains:
                            results = get_recursive_items(path, contains, [], full_path)
                    else:
                        folder = os.listdir(full_path)
                        # print(f"folder: ", folder)
                        for item in folder:
                            if item.find(".") != 0:
                                item_path = os.path.join(path, item)
                                # print(f"item: ", item_path)

                                try:
                                    file_info = get_file_info(path, item, item_path)
                                    # print(file_info)
                                    results.append(file_info)
                                except FileNotFoundError:
                                    continue
                                
                    reverse = order == 'desc'
                    if sort_by == 'name':
                        results.sort(key=lambda item:item['name'].lower(), reverse=reverse)
                    elif sort_by == 'size':
                        results.sort(key=lambda item:item['size'], reverse=reverse)
                    elif sort_by == 'modified':
                        results.sort(key=lambda item:item['modified'], reverse=reverse)
                    
                    dir_paths = get_path(full_path)
                    # print(dir_paths.items())
                    
                    return render(request, 'explorer.html', {
                        'items': results if len(results) else [],
                        'dir_path': dir_paths.items(),
                        # 'parent_path': parent_path,
                        'prev_path': prev_path,
                        'next_path': next_path,
                        'tree': menu,
                        'contains': contains if contains else '',
                        'sort_by': sort_by,
                        'order': order,
                        'path': path,
                        'tags': tags
                    })
                else:
                    return HttpResponse(f"{current_dir} isn't a directory")
        else:
            return HttpResponse(f"{current_dir} doesn't exist")
    except FileNotFoundError:
        print(f"Not found : {path}")
        raise Http404(f"Not fount : {path}")


def open_file(request, path):
    base_path = "/home"
   
    decoded_path = urllib.parse.unquote(path)
    full_path = os.path.abspath(os.path.join(base_path, decoded_path))


    if not os.path.exists(full_path) or os.path.isdir(full_path):
        raise Http404("The file does not exist or is a directory")
    
    ext = os.path.splitext(full_path)[1][1:].lower()
    allowed_ext = ['txt', 'html', 'css', 'js', 'md', 'py', 'json']
    print('full_path: ' ,full_path)
    print('ext: ' ,ext)
    if ext not in allowed_ext:
        content = "This type does not support"
    else:
        try:
            with open(full_path, 'r') as f:
                content = f.read()
        except Exception as e:
            return HttpResponse(f"Error reading file: {e}")

    back_path = os.path.dirname(path.rstrip("/"))

    # print('back_path: ' ,back_path)
    return render (request, 'view_file.html', {
        'file_name': os.path.basename(full_path),
        'file_content': content,
        'back_path': back_path,
    })

def open_media(request, path):
    base_path = "/home" 

    decoded_path = urllib.parse.unquote(path)
    full_path = os.path.abspath(os.path.join(base_path, decoded_path))


    if not os.path.exists(full_path) or os.path.isdir(full_path):
        raise Http404("The file does not exist or is a directory")
    
    mime_type, _ = mimetypes.guess_type(full_path)
    if mime_type is None:
        mime_type = 'application/octet-stream'

    return FileResponse(open(full_path, 'rb'), content_type=mime_type)


def add_tag_view(request):
    if request.method == 'POST':
        file_path = request.POST.get('file_path')
        print(file_path)
        tag = request.POST.get('tag')
        if file_path and tag:
            add_tags(file_path, [tag])
    return redirect(request.META.get('HTTP_REFERER','/'))

def remove_tag_view(request):
    print(F"remove +")
    if request.method == 'POST':
        file_path = request.POST.get('file_path')
        tag = request.POST.get('tag')
        if file_path and tag:
            remove_tags(file_path, tag)
    return redirect(request.META.get('HTTP_REFERER','/'))



    

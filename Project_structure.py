import os

def create_project_structure(base_dir):
    folders ={
        'data':['raw', 'processed'],
        'notebook': [],
        'artefacts': [],
        'dashboard':[],
        'reports':[]
    }

    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
        print(f'Created base directory: {base_dir}')

    for folder, subfolder in folders.items():
        folder_path = os.path.join(base_dir, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print(f'Created folder: {folder_path}')

        for sub in subfolder:
            subfolder_path = os.path.join(folder_path, sub)
            if not os.path.exists(subfolder_path):
                os.makedirs(subfolder_path)
                print(f'Created subfolder: {subfolder_path}')


    print('Project folder structure')


base_directory = 'MIG_Cement'

create_project_structure(base_directory)
def sort_data_alpha(file_path):

    data_from_file = []

    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            data_from_file.append(line.strip())

    data_from_file.sort()

    with open(file_path, 'w', encoding='utf-8') as file:
        for element in data_from_file:
            file.write('\n' + element)
    return data_from_file


data = sort_data_alpha(r"data\todo.txt")
print(data)

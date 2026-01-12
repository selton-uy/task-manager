import uuid
import json


class Task:
    def __init__(self, titulo,concluida=False):
        self.id = str(uuid.uuid4())
        self.titulo = titulo
        self.concluida= concluida
    
    def to_dict(self):
        return{
            'Titulo': self.titulo,
            'Concluida': 'Sim' if self.concluida else 'Não',
            'ID': self.id,
        }

class Task_manager:
    def __init__(self):
        self.lista_de_tarefas = list()

    def add(self, titulo):
        nova_task = Task(titulo)
        self.lista_de_tarefas.append(nova_task)
        return nova_task
    
    def remove(self, id):

        for task in self.lista_de_tarefas:
            if task.id == id:
                self.lista_de_tarefas.remove(task)
                return True
        raise TaskNotFoundError('Id não encontrado')
            
                           
    def concluir(self, id):
        for task in self.lista_de_tarefas:
            if task.id == id:
                if task.concluida == True:
                    raise TaskAlreadyCompleteError('Tarea já foi concluida')
                task.concluida = True
                return True
            
        raise TaskNotFoundError('Id não encontrado')
        
    def listar(self):
        lista_de_tarefas = []
        for task in self.lista_de_tarefas:
            lista = task.to_dict()
            lista_de_tarefas.append(lista)
        return lista_de_tarefas
    
    def export(self):
        tarefas_dict = [task.to_dict() for task in self.lista_de_tarefas]
        with open('tasks_manager.json', 'w', encoding='utf-8') as arquivo:
            json.dump(tarefas_dict, arquivo, indent=4,ensure_ascii=False)
      
class TaskError(Exception):
    pass
class TaskNotFoundError(Exception):
    pass
class TaskAlreadyCompleteError(Exception):
    pass
        

gerenciador = Task_manager()
gerenciador.add('Malhar')
gerenciador.add('Estudar')
gerenciador.add('Beber água')
gerenciador.add('ler')
gerenciador.add('Fazer café')
gerenciador.add('Estudar')
gerenciador.export()


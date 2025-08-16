from pymongo import MongoClient
from bson.objectid import ObjectId
from os import system

class DAO():

    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017")
        self.db = self.client["Eva4_Ejercito"]
        self.collection = self.db["Ejercito"]

#--------------------------------------------------------------------------------------------------
    
    def registrar(self, datos):
        resultado = self.collection.insert_one(datos)
        return str(resultado.inserted_id)
    
#--------------------------------------------------------------------------------------------------

    
    def obtener_todos(self):
        resultado = self.collection.find({ })
        return resultado #<-- 1.- De esta forma, con el return mandamos los datos de la variable resultado, a la variable de la funcion que mando a llamar este codigo desde Principal
    
#--------------------------------------------------------------------------------------------------

    def cantidad_soldados(self):
        cant = self.collection.count_documents({ })
        return cant
        
#--------------------------------------------------------------------------------------------------

    #esta funcion solo te dice cuantos resultados hay segun la condicion que estas buscando (buscar Soldados)
    # y devolvemos cuantos datos hay en la variable cant (si cant es 0 obviamente no mostremos nada)
    def cantidad_soldados_buscar(self,condicion):
        cant = self.collection.count_documents(
            { "identificacion.nombre":{"$regex":condicion, "$options":"i"} }
            )
        return cant
#--------------------------------------------------------------------------------------------------
    
    #Esta Funcion se manda a llamar cuando SI existen datos, 
    # por lo que mostrara todos aquellos que coincidan con la condicion
    def obtener_buscados(self, condicion):
        resultado = self.collection.find(
            { "identificacion.nombre":{"$regex":condicion, "$options":"i"} }
            )
        return resultado
    
#--------------------------------------------------------------------------------------------------

    def cantidad_soldados_condicion(self,condicion):
        cant = self.collection.count_documents({ "_id":condicion })
        return cant
    
#--------------------------------------------------------------------------------------------------


    def actualizar(self, id, datos_nuevos):
        resultado = self.collection.update_one(
            { "_id":id },
            { "$set" : datos_nuevos }
        )
        return resultado.modified_count
    
#--------------------------------------------------------------------------------------------------

    def eliminar(self, id):
            resultado = self.collection.delete_one({ "_id":id })
            return resultado.deleted_count

#--------------------------------------------------------------------------------------------------

    def obtener_por_id(self, condicion):
        resultado = self.collection.find({ "_id":condicion })
        return resultado
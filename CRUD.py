
import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="Ferreira",
    password="primarch",
    database="Warhammer"
)


cursor=conexao.cursor()

#Como criar a tabela
sql = "CREATE TABLE soldados (id INT AUTO_INCREMENT PRIMARY KEY, nome VARCHAR(255), idade INT(2), planeta VARCHAR(255))"
cursor.execute(sql)
print("Tabela criada com sucesso")
conexao.close()

# Ler a tabela
sql = "SELECT * FROM soldados"
cursor.execute(sql)
resultados = cursor.fetchall()
for resultado in resultados:
    print(resultado)
conexao.close()

#Atualizar dados na tabela
sql = "UPDATE soldados SET idade = %s WHERE id = %s"
valores= ("Primarch Ferreira", 1)
cursor.execute(sql, valores)
conexao.commit()
print(cursor.rowcount, "registro(s) atualizado(s)")
conexao.close()


#inserir dados na tabela
sql = "INSERT INTO soldados (nome, idade, planeta) VALUES (%s, %s, %s)"
valores = [
    ("Ferreira", 19, "Terra"),  ]
cursor.executemany(sql, valores)
conexao.commit()
print(cursor.rowcount, "registro(s) inserido(s)")
conexao.close()

#excluir dados na tabela
sql = "DELETE FROM soldados WHERE id = %s"
valor = (1, )
cursor.execute(sql, valor)
conexao.commit()
print(cursor.rowcount, "registro(s) deletado(s)")
conexao.close()
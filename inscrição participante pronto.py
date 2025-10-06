
class Participante: # classe que representa um participante
    def __init__(self, nome, email, telefone):
        self.nome = nome #atributo de nome 
        self.email = email # atibuto de email 
        self.telefone = telefone # atributo de telefone
        self.id = f"{nome}_{email}"  # ID único simples

    def __str__(self):
        return f"Participante: {self.nome} ({self.email})"

class Evento: # classe que representa um evento
    def __init__(self, nome, data, local, capacidade):
        self.nome = nome #atributo de nome do evento
        self.data = data # atributo de data do evento
        self.local = local # atributo de local do evento
        self.capacidade = capacidade # atributo de capacidade do evento
        self.participantes_inscritos = []  # Lista de participantes inscritos
        self.lista_espera = []  # Lista de espera quando o evento lotar

def vagas_disponiveis(self): # método para verificar vagas disponíveis
    return self.capacidade - len(self.participantes_inscritos)

def inscrever_participante(self, participante): # método para inscrever participante
    if len(self.participantes_inscritos) < self.capacidade: # verifica se há vagas disponíveis
        if participante not in self.participantes_inscritos: # verifica se o participante já está inscrito
            self.participantes_inscritos.append(participante) # adiciona participante à lista de inscritos
            return f"Inscrição confirmada para {participante.nome}" # confirma inscrição
        else:
            return f"Participante {participante.nome} já está inscrito" # informa que o participante já está inscrito
    else:
        if participante not in self.lista_espera: # verifica se o participante já está na lista de espera
            self.lista_espera.append(participante) # adiciona participante à lista de espera
            return f"Evento lotado. {participante.nome} foi adicionado à lista de espera (posição {len(self.lista_espera)})" # informa que o participante foi adicionado à lista de espera
        else:
            return f"Participante já está na lista de espera" # informa que o participante já está na lista de espera

def cancelar_inscricao(self, email): # método para cancelar inscrição
    for participante in self.participantes_inscritos:  # Cancela inscrição de um participante inscrito
        if participante.email == email:
            self.participantes_inscritos.remove(participante)
            
            if self.lista_espera: # Verifica se há alguém na lista de espera
                novo_participante = self.lista_espera.pop(0) # Remove o primeiro da lista de espera
                self.participantes_inscritos.append(novo_participante) # Adiciona à lista de inscritos
                return f"Inscrição cancelada. {novo_participante.nome} foi movido da lista de espera" # informa que o participante foi movido da lista de espera
            return "Inscrição cancelada com sucesso"  
    
   
    for participante in self.lista_espera: # Cancela inscrição de um participante na lista de espera
        if participante.email == email: # procura participante na lista de espera
            self.lista_espera.remove(participante) # remove participante da lista de espera
            return "Participante removido da lista de espera"
          
    def listar_participantes(self):  # Lista todos os participantes inscritos
        return self.participantes_inscritos
   
    def listar_lista_espera(self):  # Lista participantes na lista de espera
        return self.lista_espera

    # Mostra informações resumidas do evento
    def info_inscricoes(self):
        return f"Evento: {self.nome} | Inscritos: {len(self.participantes_inscritos)}/{self.capacidade} | Lista de espera: {len(self.lista_espera)}"


    # Registra um novo participante no sistema
    def registrar_participante(self, nome, email, telefone):
        # Verifica se o participante já existe
        for participante in self.participantes:
            if participante.email == email:
                return participante
        
        # Cria novo participante
        novo_participante = Participante(nome, email, telefone) # cria um novo participante
        self.participantes.append(novo_participante) # adiciona o novo participante à lista de participantes
        return novo_participante # retorna o novo participante 

    
    def inscrever_participante_evento(self, nome_evento, nome, email, telefone): # Inscreve participante em um evento
        evento = self.encontrar_evento(nome_evento) # procura evento pelo nome
        if not evento: # se o evento não for encontrado
            return "Evento não encontrado" 
        
        participante = self.registrar_participante(nome, email, telefone) # registra o participante
        return evento.inscrever_participante(participante) # inscreve o participante no evento
    
    def cancelar_inscricao_evento(self, nome_evento, email): # Cancela inscrição em um evento
        evento = self.encontrar_evento(nome_evento) # procura evento pelo nome
        if not evento: # se o evento não for encontrado 
            return "Evento não encontrado"
        
        return evento.cancelar_inscricao(email) # cancela a inscrição do participante no evento





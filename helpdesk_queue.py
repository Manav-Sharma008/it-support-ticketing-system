from datetime import datetime
def Display():
    choice=int(input('=== IT HELPDESK TICKETING SYSTEM ===\n'
          '1. Log Standard Ticket\n'
          '2. Log Priority Ticket\n'
          '3. Resolve Next Ticket\n'
          '4. View Waiting Queues\n'
          '5. Exit\n'
          '\n'
          'Select an option: '))
    return choice

class CircularQueues:
    def __init__(self,MaxLength):
        self.__MaxLength=MaxLength
        self.__Queue=[None for i in range (self.__MaxLength)]
        self.__FrontPointer=0
        self.__RearPointer=-1
        self.__QueueLength=0
    def isempty(self):
        if self.__QueueLength == 0:
            return True
        else:
            return False
    def isfull(self):
        if self.__QueueLength == self.__MaxLength :
            return True
        else:
            return False
    def enqueue(self,TicketAdd):
        if self.isfull() :
            return  False
        else:
            if self.__RearPointer == self.__MaxLength-1:
                self.__RearPointer = 0
            else:
                self.__RearPointer += 1
            self.__Queue[self.__RearPointer] = TicketAdd
            self.__QueueLength += 1
            return True
    def Dequeue(self):
        if self.isempty():
            return False
        else:
            ItemResolved=self.__Queue[self.__FrontPointer]
            self.__Queue[self.__FrontPointer]=None
            if self.__FrontPointer == self.__MaxLength - 1:
                self.__FrontPointer = 0
            else:
                self.__FrontPointer += 1
            self.__QueueLength-=1
            return ItemResolved
    def Snapshot(self):
        if self.isempty():
            print('(empty)')
        else:
            ind = self.__FrontPointer
            for x in range(self.__QueueLength):
                print(f'{x + 1}. {Tickets.GetID(self.__Queue[ind])} {Tickets.GetTitle(self.__Queue[ind])} [{Tickets.GetStatus(self.__Queue[ind])}]')
                if ind == self.__MaxLength - 1:
                    ind = 0
                else:
                    ind += 1
class Tickets:
    def __init__(self,ID,Title,Description,Priority):
        self.__ID=ID
        self.__Title=Title
        self.__Description=Description
        self.__priority=Priority
        self.__Status='OPEN'
        self.__CreationTime=(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.__ResolutionTime=''
    def GetID(self):
        return self.__ID
    def GetPriority(self):
        return self.__priority
    def GetStatus(self):
        return self.__Status
    def GetTitle(self):
        return self.__Title
    def Resolve(self):
        self.__Status = 'RESOLVED'
        self.__ResolutionTime = (datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    def Write_Log(self):
        file=open('resolved_tickets.txt','a')
        file.write(f'{self.__ID} | {self.__Title} | {self.__Description} | {self.__priority} | {self.__Status} | {self.__CreationTime} | {self.__ResolutionTime}\n')
        file.close()
PriorityQueue=CircularQueues(10)
StandardQueue=CircularQueues(10)
NextID=1
Choice=0
while Choice != 5:
  try:
    Choice = Display()
    if Choice == 1:
        Title = str(input('Enter the title: '))
        Description = str(input('Enter the description: '))
        ID = f'T-{NextID}'
        CurrentTicket = Tickets(ID, Title, Description, 'Standard')
        if CircularQueues.enqueue(StandardQueue, CurrentTicket):
            NextID += 1
            print(f'Logged {ID}-{Title}(Standard Queue)')
        else:
            print('Standard queue is full. Ticket not logged — resolve a ticket first.')
    elif Choice == 2:
        Title = str(input('Enter the title: '))
        Description = str(input('Enter the description: '))
        ID = f'T-{NextID}'
        CurrentTicket = Tickets(ID, Title, Description, 'Priority')
        if CircularQueues.enqueue(PriorityQueue, CurrentTicket):
            NextID += 1
            print(f'Logged {ID}-{Title}(Priority Queue)')
        else:
            print('Priority queue is full. Ticket not logged — resolve a ticket first.')
    elif Choice == 3:
        ResolveItem = PriorityQueue.Dequeue()
        if not ResolveItem:
            ResolveItem = StandardQueue.Dequeue()
            if not ResolveItem:
                print('No tickets are waiting')
            else:
                Tickets.Resolve(ResolveItem)
                Tickets.Write_Log(ResolveItem)
                print(f'Resolved {Tickets.GetID(ResolveItem)}-{Tickets.GetTitle(ResolveItem)} (Standard Queue)')
        else:
            Tickets.Resolve(ResolveItem)
            Tickets.Write_Log(ResolveItem)
            print(f'Resolved {Tickets.GetID(ResolveItem)}-{Tickets.GetTitle(ResolveItem)} (Priority Queue)')
    elif Choice == 4:
        print(f'Priority queue')
        CircularQueues.Snapshot(PriorityQueue)
        print(f'Standard queue')
        CircularQueues.Snapshot(StandardQueue)
    elif Choice == 5:
        break
    else:
        print('Enter a valid choice')
  except ValueError:
      print('Enter an int between 1 to 5 (inclusive)')

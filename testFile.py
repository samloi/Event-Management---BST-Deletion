from EventNode import EventNode
from EventTree import EventTree

def test_init():
    node = EventNode ("0101", "New Year's Day")
    assert node.date == "0101" 
    assert node.eventinfo == "New Year's Day"
    assert node.left is None
    assert node.right is None 
    assert node.parent is None  




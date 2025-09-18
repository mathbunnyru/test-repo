import os
import os as myos 

another_os = os
func_ptr = os.system

os.system.call("os")
myos.system.call("myos")
another_os.system.call("another_os")
func_ptr.call("func_ptr")

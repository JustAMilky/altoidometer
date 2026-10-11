/* Kernel heap ends where the app's DRAM window begins. */
_heap_end = 0x3FFCCEAE;

ASSERT(ADDR(.dram0.bss) + SIZEOF(.dram0.bss) <= _heap_end,
       "kernel static DRAM overlaps app DRAM")
ASSERT(ADDR(.iram0.bss) + SIZEOF(.iram0.bss) <= 0x40090000,
       "kernel IRAM overlaps app IRAM")

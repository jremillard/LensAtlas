# Camera lens, 12 elements, 235 mm, f/2.88

- lens: US6512633B2/embodiment-1
- source: US6512633B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 235
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 12 elements and 2 aspheric surfaces. The focal length is 235 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.165 | 12.746 | 1.4952 / 79.74 | element 1 |
| 2 | -235.801 | 0.335 | air |  |
| 3 | 97.249 | 11.551 | 1.4952 / 79.74 | element 2 |
| 4 | -630.979 | 3 | air |  |
| 5 | -258.395 | 2.947 | 1.6942 / 39.56 | element 3 |
| 6 | 129.673 | 62.136 | air |  |
| 7 | -594.849 | 1.992 | 1.65446 / 33.86 | element 4 |
| 8 | 3603.604 | 1.075 | air |  |
| 9 | 79.232 | 3.186 | 1.60331 / 60.74 | element 5 |
| 10 | 154.874 | 2.39 | air |  |
| 11 | -910.026 | 5.178 | 1.71736 / 29.42 | element 6 |
| 12 | -60.834 | 1.474 | 1.60311 / 60.74 | element 7 |
| 13 | 142.908 | 3 | air |  |
| 14 | -186.598 | 1.354 | 1.67 / 57.07 | element 8 |
| 15 | 73.964 | 16.33 | air |  |
| 16 | infinity | 3 | air | stop |
| 17 | 55.444 | 6 | 1.5817 / 69.75 | element 9 |
| 18 | -71.284 | 1.2 | 1.80741 / 31.59 | element 10 |
| 19 | -130.133 | 1.144 | air |  |
| 20 | 70.937 | 4 | 1.7725 / 49.77 | element 11 |
| 21 | 41.243 | 5 | air |  |
| 22 | -59.589 | 2 | 1.7106 / 43.2 | element 12 |
| 23 | -46.43 | 7.391 | air |  |
| 24 | infinity | 1.434 | 1.5168 / 64.2 |  |
| 25 | infinity | 65.453722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 19 | 0 | 9.8497E-07 | -3.4633E-10 |
| 20 | 0 | -3.5028E-08 | -2.5074E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 235 | mm | 0.94 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focusing: the table is for an object at infinity. For an object at 1774.67 in front of surface 1
  the patent prints 16.062 behind surface 10 and 2.658 behind surface 15.

# Zoom lens, 4 elements, 25.57 to 49.22 mm, f/8 to 11

- lens: US5428480A/example-1
- source: US5428480A
- example: Table 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.57 to 49.22
- f_number: 8 to 11
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak plastic element". It has
4 elements and 1 aspheric surface. The focal length is 25.57 to 49.22 mm at f/8 to 11. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 25.57 | 8 | 12.69 | 7.27 |
| 2 | 49.22 | 11 | 5.05 | 36.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.69 | 2.46 | 1.813 / 25.3 | element 1 |
| 2 | -14.49 | 1 | air |  |
| 3 | 17.82 | 7.68 | 1.489 / 70.2 | element 2 |
| 4 | -13.06 | d4 | air |  |
| 5 | -6.93 | 1.5 | 1.493 / 57.2 | element 3 |
| 6 | -8.11 | 0.1 | air | asphere |
| 7 | -17.67 | 0.5 | 1.697 / 50.5 | element 4 |
| 8 | -203.84 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.7184E-05 | 1.2695E-06 | -1.813E-08 | -3.8821E-11 | 1.3043E-12 | 8.2291E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.57 | mm | 0.102 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.27 | mm | 0.15342 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 49.22 | mm | 0.197 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.52 | mm | 0.29532 | printed | Table 1 in text.md |
| element_1 | focal length of element 1 |  | -70.67 | mm | 0.03 | printed | Table 1A in text.md |
| element_2 | focal length of element 2 |  | 16.78 | mm | 0.03 | printed | Table 1A in text.md |
| element_3 | focal length of element 3 |  | -165.87 | mm | 0.8 | printed | Table 1A in text.md |
| element_4 | focal length of element 4 |  | -27.79 | mm | 0.03 | printed | Table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the first two elements without a distance, and the half field at 20
  degrees or more.
- The table prints the radius of R3 as -17.82. The claims call this lens biconvex, and its printed
  focal length of 16.78 mm asks for +17.82; with it all focal lengths and image distances follow to
  0.02 %.
- The printed space of 35.92 behind R8 is close to the image distance at 49.22 mm and is not used.
- The table was read by an AI from the text of the patent and traced before it was taken.

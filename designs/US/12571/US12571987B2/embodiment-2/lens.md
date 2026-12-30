# Camera lens, 4 elements, 18.003 mm, f/3.6

- lens: US12571987B2/embodiment-2
- source: US12571987B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.003
- f_number: 3.6
- wavelength_um: 0.555
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 18.003 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.428 | 1.2 | 1.537 / 55.7 | element 1, asphere |
| 2 | -23.359 | 0.3 | air | asphere |
| 3 | -13.891 | 0.8 | 1.57 / 37.4 | element 2, asphere |
| 4 | -14.166 | 0.3 | air | asphere |
| 5 | -15.3029 | 0.8 | 1.57 / 37.4 | element 3, asphere |
| 6 | -41.1437 | 0.177 | air | asphere |
| 7 | -32.728 | 0.545 | 1.619 / 25.9 | element 4, asphere |
| 8 | 15.6308 | 1 | air | asphere |
| 9 | infinity | 2.5 | 1.518 / 64.2 |  |
| 10 | infinity | 11.5 | 1.518 / 64.2 |  |
| 11 | infinity | 3 | 1.518 / 64.2 |  |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 0.21 | 1.518 / 64.2 |  |
| 14 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.427289636 | 1.35352E-04 | -3.6135E-05 |
| 2 | -10.96366395 | 7.23892E-05 | 8.20897E-05 |
| 3 | -6.51352873 | 5.29063E-04 | 1.6957E-04 |
| 4 | -37.04127429 | -8.64E-06 | 3.03313E-04 |
| 5 | -10.76862408 | 3.678668E-03 | 3.38754E-04 |
| 6 | -98.79646204 | 1.369146E-03 | 5.35777E-04 |
| 7 | -94.95677185 | 1.178011E-03 | 2.20387E-04 |
| 8 | -12.94419926 | 4.860345E-03 | -1.42782E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.003 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.329 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22284.9 | mm | 178 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -43.24 | mm | 0.346 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.025 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, back focus.
- Field: the plots of the patent are labelled up to this height.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at 555 nm (green), none at the d line: 1.518 is the glass with
  1.51680 at the d line.

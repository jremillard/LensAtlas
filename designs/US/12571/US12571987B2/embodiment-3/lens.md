# Camera lens, 4 elements, 18.001 mm, f/3.7

- lens: US12571987B2/embodiment-3
- source: US12571987B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.001
- f_number: 3.7
- wavelength_um: 0.555
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 18.001 mm at f/3.7.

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
| 1 | 5.229 | 1.001 | 1.498 / 81.6 | element 1 |
| 2 | -46.247 | 0.148 | air |  |
| 3 | 25.712 | 0.4 | 1.537 / 55.7 | element 2, asphere |
| 4 | 15.826 | 0.3 | air | asphere |
| 5 | 15.8359 | 0.4 | 1.537 / 55.7 | element 3, asphere |
| 6 | 11.0379 | 0.145 | air | asphere |
| 7 | 4.50157 | 0.8 | 1.644 / 23.5 | element 4, asphere |
| 8 | 3.202 | 1 | air | asphere |
| 9 | infinity | 2.5 | 1.518 / 64.2 |  |
| 10 | infinity | 11.5 | 1.518 / 64.2 |  |
| 11 | infinity | 3 | 1.518 / 64.2 |  |
| 12 | infinity | 0.3 | air |  |
| 13 | infinity | 0.21 | 1.518 / 64.2 |  |
| 14 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 23.54978475 | -7.95947E-04 | 2.60425E-05 |
| 4 | 24.73861693 | -1.35536E-04 | -3.97628E-05 |
| 5 | -33.69839484 | 1.1868E-03 | 1.17472E-04 |
| 6 | -6.633497026 | 1.22465E-04 | 2.03323E-04 |
| 7 | 1.386368601 | -1.414292E-03 | -4.50214E-04 |
| 8 | 0.374421533 | -1.05035E-03 | -6.80993E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.001 | mm | 0.072 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.493 | mm | 0.0759 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -77.803 | mm | 0.622 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -69.928 | mm | 0.559 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.694 | mm | 0.182 | printed | TABLE-US-00005 or the text next to it |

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
  plastics that have this index at 555 nm (green), none at the d line: 1.498 is the glass with
  1.49700 at the d line.

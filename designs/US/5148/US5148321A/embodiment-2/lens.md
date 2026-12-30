# Zoom lens, 8 elements, 35 to 70 mm, f/4.5 to 7.44

- lens: US5148321A/embodiment-2
- source: US5148321A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 7.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 35 to 70 mm at f/4.5 to 7.44. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d12 | d15 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 4.029 | 10.478 | 9.808223 |
| 2 | 50 | not given | 8.779 | 5.728 | 21.13468 |
| 3 | 70 | 7.44 | 12.374 | 2.133 | 35.81726 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2166 | 1.05 | 1.78472 / 25.71 | element 1 |
| 2 | 10.5466 | 2.6711 | 1.72 / 50.25 | element 2 |
| 3 | 19.4623 | d3 | air |  |
| 4 | infinity | 1.32 | air | stop |
| 5 | -13.8694 | 0.8 | 1.834 / 37.16 | element 3 |
| 6 | -36.1091 | 0.1 | air |  |
| 7 | 11.1824 | 1.3767 | 1.7432 / 49.31 | element 4 |
| 8 | 11.1428 | 0.7143 | air |  |
| 9 | 40.7934 | 1.8992 | 1.56384 / 60.69 | element 5 |
| 10 | -19.5472 | 1.5738 | air | asphere |
| 11 | -27.8 | 1.83 | 1.57501 / 41.49 | element 6 |
| 12 | -12.4168 | d12 | air |  |
| 13 | -13.0391 | 0.1 | 1.52492 / 51.77 | element 7, asphere |
| 14 | -17.401 | 1.5796 | 1.51633 / 64.15 | element 8 |
| 15 | 181.288 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.3581E-04 | 5.9395E-06 | -4.9882E-07 | 1.7117E-08 |
| 13 | 0 | 6.5586E-05 | 8.7679E-07 | -6.5144E-09 | 3.731E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B, C and D are the aspheric terms of 4th, 6th, 8th and 10th order.
- The table of spaces prints the shortest focal length as 25; the heading prints 35 and the spaces
  give 35.00. 35 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

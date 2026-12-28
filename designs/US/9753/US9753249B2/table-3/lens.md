# Camera lens, 7 elements, 8.58 mm, f/1.7

- lens: US9753249B2/table-3
- source: US9753249B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.58
- f_number: 1.7
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements with spherical surfaces only. The focal length is
8.58 mm at f/1.7, with a half field of 20.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.842 | 0.75 | 1.603 / 38 | element 1 |
| 2 | -19.922 | 0.1 | air |  |
| 3 | 13.634 | 1.429 | 1.8 / 42.2 | element 2 |
| 4 | -38.766 | 0.198 | air |  |
| 5 | infinity | 0.615 | air | stop |
| 6 | -12.943 | 5 | 1.847 / 23.8 | element 3, conic |
| 7 | -12.011 | 0.2 | air | conic |
| 8 | 21.398 | 1.653 | 1.741 / 52.6 | element 4 |
| 9 | -36.036 | 0.1 | air |  |
| 10 | 12.976 | 3.529 | 1.806 / 40.9 | element 5 |
| 11 | -5.501 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -5.499 | 3.8 | 1.847 / 23.8 | element 7 |
| 13 | 7.779 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.579 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | 1.0004 |
| 7 | -1.7157 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.58 | mm | 0.0343 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.65 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.77 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 56.94 | mm | 0.456 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.34 | mm | 0.147 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.36 | mm | 0.0269 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

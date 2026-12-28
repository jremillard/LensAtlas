# Camera lens, 7 elements, 8.74 mm, f/1.5

- lens: US9753249B2/table-1
- source: US9753249B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.74
- f_number: 1.5
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 7 elements and 2 aspheric surfaces. The focal length is 8.74 mm
at f/1.5, with a half field of 19.7 degrees.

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
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.934 | 0.75 | 1.603 / 38 | element 1, asphere |
| 2 | 6.857 | 0.379 | air | asphere |
| 3 | 8.582 | 1.843 | 1.8 / 42.2 | element 2 |
| 4 | 25.051 | 1.895 | air |  |
| 5 | infinity | -0.392 | air | stop |
| 6 | 7.635 | 2.346 | 1.816 / 46.6 | element 3 |
| 7 | 7.335 | 1.115 | air |  |
| 8 | -87.675 | 1.899 | 1.755 / 52.3 | element 4 |
| 9 | -7.707 | 0.1 | air |  |
| 10 | 10.574 | 4.279 | 1.806 / 40.9 | element 5 |
| 11 | -5.501 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -5.499 | 3.8 | 1.847 / 23.8 | element 7 |
| 13 | 9.274 | 1 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 25 | -9.6626E-05 | -2.1707E-05 |
| 2 | 0.37464 | 3.2339E-04 | -1.9065E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.74 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.88 | mm | 0.095 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.55 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 91 | mm | 0.728 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.08 | mm | 0.0886 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.09 | mm | 0.0407 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

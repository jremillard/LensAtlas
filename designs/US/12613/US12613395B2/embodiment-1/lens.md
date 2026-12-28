# Wide-angle lens, 6 elements, 3.41 mm, f/1.65

- lens: US12613395B2/embodiment-1
- source: US12613395B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 1.65
- half_field_deg: 69.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 3.41 mm at f/1.65, with
a half field of 69.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.4372 | 0.855 | 1.806 / 40.7 | element 1, asphere |
| 2 | 3.4181 | 3.6 | air | asphere |
| 3 | -31.2425 | 0.7 | 1.693 / 53.2 | element 2, asphere |
| 4 | 7.9408 | 1.509 | air | asphere |
| 5 | 12.9662 | 3.628 | 2.002 / 19.3 | element 3, asphere |
| 6 | 44.8779 | 0.42 | air | asphere |
| 7 | infinity | 0.246 | air | stop |
| 8 | -14.0972 | 3.219 | 1.619 / 63.9 | element 4, asphere |
| 9 | -5.363 | 1.235 | air | asphere |
| 10 | infinity | 1.21 | air |  |
| 11 | 6.1996 | 4.81 | 1.619 / 63.9 | element 5, asphere |
| 12 | -4.9304 | 0.1 | air | asphere |
| 13 | -5.334 | 3.809 | 2.002 / 19.3 | element 6, asphere |
| 14 | -14.6783 | 0.805 | air | asphere |
| 15 | infinity | 0.9 | 1.517 / 64.2 |  |
| 16 | infinity | 2.899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.82044 | 4.21479E-03 | -2.67817E-04 | 6.97831E-06 | -8.60135E-08 | 4.27907E-10 |
| 2 | -1.47008 | 8.24354E-03 | -1.63034E-04 | -3.11717E-05 | 1.66723E-06 | -2.40246E-08 |
| 3 | 0 | 1.13296E-03 | 3.15146E-04 | -3.49448E-05 | 1.27968E-06 | -1.65856E-08 |
| 4 | 4.33168 | 1.12825E-03 | 6.0972E-04 | -2.5843E-05 | 1.35828E-06 | -1.48639E-07 |
| 5 | 6.23176 | 3.6773E-04 | 1.38116E-04 | -7.28537E-06 | -7.12331E-08 | -1.0785E-08 |
| 6 | 0 | 3.08656E-03 | 2.46556E-04 | -1.43604E-05 | 3.04617E-06 | -4.81447E-07 |
| 8 | 0 | 1.63274E-03 | 2.19036E-04 | -5.32827E-05 | 9.34499E-06 | -9.00778E-07 |
| 9 | 0.985295 | -5.26817E-04 | 5.66444E-05 | 1.69512E-06 | -3.01453E-07 | 1.81771E-08 |
| 11 | -1.43587 | -4.9805E-04 | 4.59172E-05 | -1.65427E-06 | 3.69667E-08 | -3.5269E-10 |
| 12 | -0.806455 | 1.07356E-03 | 7.04063E-05 | -5.01875E-06 | 1.56285E-07 | -1.64589E-09 |
| 13 | -0.706837 | 1.1856E-03 | 1.57847E-05 | -2.19578E-06 | 1.15237E-07 | -1.80141E-09 |
| 14 | -7.45136 | 1.08704E-03 | -4.81748E-05 | 1.38033E-06 | -8.31239E-09 | 2.21269E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.06 | mm | 0.0725 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.22 | mm | 0.138 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.26 | mm | 0.0981 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.32 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.51 | mm | 0.0841 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

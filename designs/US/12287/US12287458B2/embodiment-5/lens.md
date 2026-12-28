# Camera lens, 5 elements, 31.04 mm, f/3.4

- lens: US12287458B2/embodiment-5
- source: US12287458B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.04
- f_number: 3.4
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 31.04 mm at f/3.4, with a half field of 12 degrees.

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
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.265 | 2.218 | 1.581 / 40.9 | element 1, asphere |
| 2 | 33.86 | 0.776 | air | asphere |
| 3 | -45.512 | 1.351 | 1.71 / 16 | element 2, asphere |
| 4 | 10.438 | 0.686 | air | asphere |
| 5 | infinity | -0.157 | air | stop |
| 6 | 61.961 | 1.8 | 1.669 / 19.5 | element 3, asphere |
| 7 | -10.51 | 0.432 | air | asphere |
| 8 | 7.724 | 1.699 | 1.66 / 20.4 | element 4, asphere |
| 9 | 5.652 | 0.951 | air | asphere |
| 10 | 4.728 | 0.75 | 1.534 / 56 | element 5, asphere |
| 11 | 4.641 | 10 | air | asphere |
| 12 | infinity | 0.56 | 1.517 / 64.2 |  |
| 13 | infinity | 10.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.21964 | 1.6314E-05 | -4.82E-06 | -4.3278E-08 | -6.7081E-09 | -1.9842E-10 | 1.4426E-12 | 0 |
| 2 | 21.005 | -3.3548E-05 | -2.4007E-07 | 1.7001E-07 | -6.0413E-08 | 1.203E-09 | 2.6136E-12 | 0 |
| 3 | 9.2273 | -2.0618E-03 | 2.4066E-04 | -1.6711E-05 | 7.25E-07 | -1.7989E-08 | 1.9551E-10 | 0 |
| 4 | -2.4186 | -3.6449E-03 | 5.1488E-04 | -4.3937E-05 | 2.1899E-06 | -5.6347E-08 | 5.6462E-10 | 0 |
| 6 | 32.613 | -4.5222E-05 | 2.225E-04 | -2.4224E-05 | 1.2207E-06 | -2.2822E-08 | -1.0615E-10 | 6.0281E-12 |
| 7 | -24.604 | 1.6111E-04 | 5.325E-06 | -3.5172E-06 | 5.2719E-07 | -3.5473E-08 | 1.2873E-09 | -1.9048E-11 |
| 8 | -3.0373 | 1.0567E-03 | -1.498E-04 | 1.7747E-05 | -1.1147E-06 | 3.8455E-08 | -6.4037E-10 | 2.0037E-12 |
| 9 | -9.6308 | 2.4566E-03 | -1.8032E-04 | 2.5016E-05 | -2.1225E-06 | 1.0966E-07 | -3.0137E-09 | 2.4311E-11 |
| 10 | -5.5541 | -5.958E-05 | -2.0999E-04 | 2.11E-05 | -1.6721E-06 | 9.0821E-08 | -2.9994E-09 | 3.7088E-11 |
| 11 | -2.3395 | -2.1784E-03 | 1.3461E-05 | -1.4267E-06 | 1.4847E-07 | -6.6123E-09 | -1.3762E-10 | 9.9409E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.04 | mm | 0.124 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 21.23 | mm | 0.17 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.84 | mm | 0.0947 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.57 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -47.38 | mm | 0.379 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 235.26 | mm | 1.88 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

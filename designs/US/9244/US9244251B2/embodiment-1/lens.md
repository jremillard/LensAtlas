# Miniature camera lens, 4 elements, 1.47 mm

- lens: US9244251B2/embodiment-1
- source: US9244251B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.47
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sekonix Co., Ltd. from the patent "Wide-angle photographic lens system
enabling correction of distortion". It has 4 elements and 8 aspheric surfaces. The focal length is
1.47 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.232 | 0.42 | 1.531 / 55.8 | element 1, asphere |
| 2 | -4.523 | 0.39 | air | asphere |
| 3 | infinity | 0.11 | air | stop in the patent, stop |
| 4 | -3.864 | 0.52 | 1.531 / 55.8 | element 2, asphere |
| 5 | -0.993 | 0.09 | air | asphere |
| 6 | -1.381 | 0.69 | 1.531 / 55.8 | element 3, asphere |
| 7 | -0.594 | 0.03 | air | asphere |
| 8 | 1.158 | 0.3 | 1.6375 / 23 | element 4, asphere |
| 9 | 0.559 | 0.25 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.85656E-01 | -3.89214E-01 | 3.15686E-01 | -1.17287E-01 | -4.73153E-04 | 1.06043E-02 |
| 2 | 0 | 6.79828E-01 | -1.56009E+00 | 3.15566E+00 | -4.01509E+00 | 2.81505E+00 | -7.92998E-01 |
| 4 | 0 | -3.64682E-01 | -3.44106E+00 | 2.876E+01 | -6.23894E+01 | -1.45861E+01 | -2.68636E+00 |
| 5 | 0 | 3.06079E-01 | 5.68396E-01 | -4.92761E+00 | 6.71872E+00 | 0 | 0 |
| 6 | 0 | 7.89712E-01 | -4.45671E-01 | 1.79649E-01 | 8.69763E-03 | 0 | 0 |
| 7 | -0.8997 | 8.77006E-01 | -2.27001E+00 | 3.45943E+00 | -1.74291E-01 | -2.9265E+00 | 1.61054E+00 |
| 8 | 0 | -6.68796E-01 | -2.33125E-01 | 6.38352E-01 | -3.76125E-01 | 0 | 0 |
| 9 | -3.6548 | -2.8169E-01 | 4.44769E-02 | 1.39017E-01 | -1.44531E-01 | 5.6054E-02 | -8.54572E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.47 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 34.54 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element1` (calculated -248.04). The patent means something else, or the number was misread.

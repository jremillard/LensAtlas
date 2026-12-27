# Miniature camera lens, 5 elements, 2.992 mm

- lens: US10215967B2/embodiment-2
- source: US10215967B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.992
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 2.992 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.28355142 | 7.626 | 2.001 / 29.13 | element 1, conic |
| 2 | 6.432837885 | 6.878 | air | conic |
| 3 | -22.13007388 | 14.559 | 2.002 / 19.32 | element 2, asphere |
| 4 | -21.40167373 | 5.335 | air | asphere |
| 5 | infinity | 2.398 | air | stop |
| 6 | 8.216475952 | 3.448 | 1.497 / 81.56 | element 3, asphere |
| 7 | -17.28460176 | 0.2 | air | asphere |
| 8 | 5.643232228 | 3.32 | 1.497 / 81.56 | element 4, asphere |
| 9 | -7.804216348 | 0.2 | air | asphere |
| 10 | -8.698915212 | 1.39 | 2.002 / 19.32 | element 5, asphere |
| 11 | 15.15272318 | 2.646 | air | asphere |
| 12 | infinity | 1 | 1.517 / 64.135 |  |
| 13 | infinity | 0.972 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.0001 | 0 | 0 |
| 2 | -1.0001 | 0 | 0 |
| 3 | -1 | 7.051013E-03 | 0 |
| 4 | -1 | 2.111711E-04 | 0 |
| 6 | -1 | 3.167979E-04 | 0 |
| 7 | -1 | 1.692276E-04 | 0 |
| 8 | -1 | -1.968708E-04 | 0 |
| 9 | -1 | 1.601234E-03 | 0 |
| 10 | -1 | 3.571781E-04 | 9.208944E-07 |
| 11 | -1 | 8.994073E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9922 | mm | 0.012 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.92369 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 59.9451 | mm | 0.48 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.7622 | mm | 0.0941 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.19594 | mm | 0.0576 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.42046 | mm | 0.0434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated 58.9726), `f_element5` (calculated -5.359). The patent means something
  else, or the number was misread.

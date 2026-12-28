# Camera lens, 13 elements, 83 mm, f/1.24

- lens: US10866390B2/table-2
- source: US10866390B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83
- f_number: 1.24
- half_field_deg: 14.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 83 mm at f/1.24, with a
half field of 14.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.121 | 5.53 | 1.6968 / 55.5 | element 1 |
| 2 | 121.753 | 0.3 | air |  |
| 3 | 49.386 | 12.6 | 1.497 / 81.5 | element 2 |
| 4 | 109.809 | 0.3 | air |  |
| 5 | 39.228 | 13.13 | 1.497 / 81.5 | element 3 |
| 6 | 219.136 | 0.5 | air |  |
| 7 | 71.446 | 2.5 | 1.72047 / 34.7 | element 4, asphere |
| 8 | 26.788 | 16.94 | air |  |
| 9 | infinity | 9.33 | air | stop |
| 10 | -66.103 | 1.6 | 1.66565 / 35.6 | element 5 |
| 11 | 41.594 | 1 | 1.60401 / 24.2 | element 6 |
| 12 | 53.417 | 10.3 | 1.83481 / 42.7 | element 7 |
| 13 | -52.889 | 1.22 | air |  |
| 14 | -39.176 | 1.6 | 1.5927 / 35.3 | element 8 |
| 15 | 77.248 | 9.71 | 1.90043 / 37.4 | element 9 |
| 16 | -66.143 | 1.5 | air |  |
| 17 | 128.257 | 9.81 | 1.804 / 46.5 | element 10 |
| 18 | -33.289 | 2 | 1.6727 / 32.1 | element 11 |
| 19 | -162.603 | 0.36 | air |  |
| 20 | -484.864 | 2 | 1.48749 / 70.2 | element 12 |
| 21 | 130.368 | 5.08 | air |  |
| 22 | -45.257 | 3 | 1.90043 / 37.4 | element 13 |
| 23 | -166.614 | 13.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -1.91492E-06 | -2.80846E-10 | 1.97914E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83 | mm | 0.332 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.5 | mm | 0.054 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.61 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.

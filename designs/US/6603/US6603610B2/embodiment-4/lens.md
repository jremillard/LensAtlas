# Camera lens, 9 elements, 30.9 mm, f/1.85

- lens: US6603610B2/embodiment-4
- source: US6603610B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: 1.85
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 30.9 mm at f/1.85, with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.592 | 3.8 | 1.7725 / 49.6 | element 1 |
| 2 | -600.737 | 0.1 | air |  |
| 3 | 204.372 | 1.67 | 1.62713 / 35.2 | element 2 |
| 4 | 21.638 | 5.33 | air |  |
| 5 | 81.276 | 1.5 | 1.618 / 63.4 | element 3 |
| 6 | 31.87 | 9.15 | air |  |
| 7 | 36.155 | 4.16 | 1.834 / 37.2 | element 4 |
| 8 | -205.958 | 8.96 | air |  |
| 9 | -38.076 | 1.5 | 1.52 / 50.8 | element 5 |
| 10 | 18 | 9.19 | 1.81 / 47.3 | element 6 |
| 11 | -55.227 | 0.7 | air |  |
| 12 | infinity | 4.92 | air | stop in the patent, stop |
| 13 | -22.345 | 1.5 | 1.81874 / 24.7 | 12 in the patent, element 7 |
| 14 | 41.606 | 4.09 | 1.7275 / 40.3 | 13 in the patent, element 8 |
| 15 | -61.973 | 0.1 | air | 14 in the patent, asphere |
| 16 | -3505.674 | 4.42 | 1.72916 / 54.7 | 15 in the patent, element 9 |
| 17 | -25.02 | 36.9 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.266E-05 | 3.59E-08 | -6E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.9 | mm | 0.148 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 16 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

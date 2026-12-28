# Camera lens, 15 elements, 17.15 mm, f/1.26

- lens: US10073255B2/example-3
- source: US10073255B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.15
- f_number: 1.26
- half_field_deg: 33.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single focal length lens and optical apparatus
using the same". It has 15 elements and 6 aspheric surfaces. The focal length is 17.15 mm at f/1.26,
with a half field of 33.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.035 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.026 | 2.5 | 1.48749 / 70.23 | element 1 |
| 2 | 15.89 | 6.59 | air |  |
| 3 | 49.38 | 2.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.883 | 3.78 | air | asphere |
| 5 | 36.123 | 5.5 | 2.001 / 29.13 | element 3 |
| 6 | -46.913 | 1.27 | 1.6398 / 34.46 | element 4 |
| 7 | 22.472 | 6.1 | air |  |
| 8 | -17.446 | 1.5 | 1.673 / 38.15 | element 5 |
| 9 | 99.74 | 3 | 1.59349 / 67 | element 6 |
| 10 | -152.014 | 0.23 | air |  |
| 11 | -672.762 | 4.69 | 1.762 / 40.1 | element 7 |
| 12 | -28.555 | 1 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 44.126 | 8.18 | 1.59282 / 68.63 | element 8 |
| 15 | -44.126 | 0.2 | air |  |
| 16 | 81.931 | 6.16 | 1.437 / 95.1 | element 9 |
| 17 | -45.479 | 1.47 | 1.80518 / 25.42 | element 10 |
| 18 | -140.099 | 0.2 | air |  |
| 19 | 46.606 | 2.5 | 1.7432 / 49.34 | element 11, asphere |
| 20 | 32.114 | 2.48 | air | asphere |
| 21 | 47.549 | 8.52 | 1.497 / 81.61 | element 12, asphere |
| 22 | -28.01 | 1.98 | air | asphere |
| 23 | 167.629 | 2.05 | 1.84666 / 23.78 | element 13 |
| 24 | -167.629 | 1 | 1.6727 / 32.1 | element 14 |
| 25 | 20.452 | 7.91 | air |  |
| 26 | 30.472 | 4.88 | 1.59282 / 68.63 | element 15 |
| 27 | -58.696 | 11.14 | air |  |
| 28 | infinity | 4.11 | 1.51633 / 64.14 |  |
| 29 | infinity | 2.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.102E-05 | -2.6198E-08 | 1.23579E-10 |
| 4 | -1.01 | 3.30747E-05 | -9.37804E-09 | 8.11522E-11 |
| 19 | 0 | 1.16974E-05 | -7.20617E-08 | -6.2213E-11 |
| 20 | 0 | 3.12669E-05 | -3.36762E-08 | 1.97108E-11 |
| 21 | 0 | 5.76048E-06 | 3.945E-08 | 1.1164E-10 |
| 22 | 0 | 1.09484E-05 | -2.61853E-08 | 7.66353E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.15 | mm | 0.0686 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.035 deg | 10.87 | mm | 0.217 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 10.5643): table data and f agree; real chief ray at the
  printed half angle gives 10.56, about 3% under the printed IH in all four examples (probably the
  patent's sensor height or field angle convention, not a misread).

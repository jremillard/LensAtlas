# Camera lens, 15 elements, 16.67 mm, f/1.24

- lens: US10073255B2/example-4
- source: US10073255B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.67
- f_number: 1.24
- half_field_deg: 33.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single focal length lens and optical apparatus
using the same". It has 15 elements and 6 aspheric surfaces. The focal length is 16.67 mm at f/1.24,
with a half field of 33.77 degrees.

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
- Half field: 33.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.06 | 2.48 | 1.48749 / 70.23 | element 1 |
| 2 | 15.89 | 6.27 | air |  |
| 3 | 36.526 | 2.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.421 | 4.13 | air | asphere |
| 5 | 40.489 | 5.59 | 2.001 / 29.13 | element 3 |
| 6 | -40.489 | 1.3 | 1.60342 / 38.03 | element 4 |
| 7 | 21.327 | 5.94 | air |  |
| 8 | -18.152 | 1.5 | 1.673 / 38.15 | element 5 |
| 9 | 51.277 | 4.81 | 1.59282 / 68.63 | element 6 |
| 10 | -51.277 | 0.24 | air |  |
| 11 | -86.319 | 4.02 | 1.762 / 40.1 | element 7 |
| 12 | -27.68 | 1 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 48.618 | 7.37 | 1.59282 / 68.63 | element 8 |
| 15 | -48.618 | 0.2 | air |  |
| 16 | 76.695 | 1.59 | 1.84666 / 23.78 | element 9 |
| 17 | 45.653 | 5.54 | 1.437 / 95.1 | element 10 |
| 18 | -94.33 | 0.2 | air |  |
| 19 | 81.029 | 2.49 | 1.7432 / 49.34 | element 11, asphere |
| 20 | 38.257 | 2.66 | air | asphere |
| 21 | 51.308 | 8.63 | 1.497 / 81.61 | element 12, asphere |
| 22 | -26.655 | 1.98 | air | asphere |
| 23 | 247.923 | 2.14 | 1.85025 / 30.05 | element 13 |
| 24 | -99.447 | 1 | 1.6668 / 33.05 | element 14 |
| 25 | 19.8 | 7.57 | air |  |
| 26 | 29.883 | 5.18 | 1.59282 / 68.63 | element 15 |
| 27 | -53.477 | 11 | air |  |
| 28 | infinity | 4.11 | 1.51633 / 64.14 |  |
| 29 | infinity | 2.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.39453E-06 | -5.82819E-08 | 1.46593E-10 |
| 4 | -0.828 | 2.81137E-05 | -6.66953E-08 | 2.46322E-13 |
| 19 | 0 | -3.96187E-07 | 1.84354E-08 | -1.16042E-10 |
| 20 | 0 | 1.87054E-05 | 8.61743E-08 | -4.73479E-11 |
| 21 | 0 | 1.05728E-05 | 7.4274E-08 | -4.38814E-11 |
| 22 | 0 | 1.35526E-05 | -2.20924E-08 | -2.06785E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.67 | mm | 0.0667 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.775 deg | 10.81 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 10.4895): table data and f agree; real chief ray at the
  printed half angle gives 10.49, about 3% under the printed IH in all four examples (probably the
  patent's sensor height or field angle convention, not a misread).

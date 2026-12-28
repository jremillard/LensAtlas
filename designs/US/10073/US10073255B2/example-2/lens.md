# Camera lens, 16 elements, 12.24 mm, f/1.26

- lens: US10073255B2/example-2
- source: US10073255B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.24
- f_number: 1.26
- half_field_deg: 42.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Single focal length lens and optical apparatus
using the same". It has 16 elements and 6 aspheric surfaces. The focal length is 12.24 mm at f/1.26,
with a half field of 42.62 degrees.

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
- Half field: 42.615 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.043 | 2.75 | 1.59282 / 68.63 | element 1 |
| 2 | 15.055 | 5.47 | air |  |
| 3 | 32.816 | 3 | 1.497 / 81.61 | element 2, asphere |
| 4 | 11.82 | 12.92 | air | asphere |
| 5 | -18.331 | 1.51 | 1.804 / 46.57 | element 3 |
| 6 | -103.368 | 2.85 | 1.84666 / 23.78 | element 4 |
| 7 | -31.726 | 0.23 | air |  |
| 8 | 82.178 | 7.23 | 1.6485 / 53.02 | element 5 |
| 9 | -17.28 | 1.5 | 1.69895 / 30.13 | element 6 |
| 10 | 73.656 | 2.79 | 1.43875 / 94.93 | element 7 |
| 11 | -610.867 | 1 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 56.879 | 5.3 | 1.80518 / 25.42 | element 8 |
| 14 | -59.444 | 0.2 | air |  |
| 15 | 46.254 | 5.58 | 1.497 / 81.61 | element 9 |
| 16 | -65.174 | 2.14 | air |  |
| 17 | -160.136 | 6 | 1.43875 / 94.93 | element 10 |
| 18 | -20.354 | 1.5 | 1.6668 / 33.05 | element 11 |
| 19 | 42.211 | 2.43 | air |  |
| 20 | -2987.084 | 3.24 | 1.8061 / 40.88 | element 12, asphere |
| 21 | -70.729 | 0.2 | air | asphere |
| 22 | 29.292 | 8.51 | 1.497 / 81.61 | element 13, asphere |
| 23 | -25.097 | 1.98 | air | asphere |
| 24 | 62.146 | 2 | 1.59282 / 68.63 | element 14 |
| 25 | 105.744 | 0.8 | 1.6668 / 33.05 | element 15 |
| 26 | 19.165 | 5.8 | air |  |
| 27 | 37.666 | 4 | 1.497 / 81.61 | element 16 |
| 28 | -55.696 | 9.4 | air |  |
| 29 | infinity | 4.11 | 1.51633 / 64.14 |  |
| 30 | infinity | 2.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.25777E-06 | 2.71488E-08 | 2.37707E-10 | -1.31085E-13 |
| 4 | -1.06 | 3.84307E-05 | 1.52123E-08 | 1.39055E-09 | -8.18815E-13 |
| 20 | 0 | -1.9114E-05 | 6.65182E-08 | 1.81417E-10 | -2.82387E-13 |
| 21 | 0 | 5.42178E-06 | 5.18614E-08 | 3.35488E-10 | -8.59916E-13 |
| 22 | 0 | 2.11946E-06 | -2.98337E-08 | 3.43568E-11 | 0 |
| 23 | 0 | 1.05949E-05 | -2.62754E-08 | 9.64274E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.24 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.615 deg | 10.47 | mm | 0.209 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 10.1861): table data and f agree; real chief ray at the
  printed half angle gives 10.19, about 3% under the printed IH in all four examples (probably the
  patent's sensor height or field angle convention, not a misread).

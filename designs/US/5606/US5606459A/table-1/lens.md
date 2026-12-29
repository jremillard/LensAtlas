# Camera lens, 15 elements, 24.702 mm, f/3.6

- lens: US5606459A/table-1
- source: US5606459A
- example: Table 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.702
- f_number: 3.6
- half_field_deg: 42.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "High magnification zoom lens". It has 15
elements and one aspheric surface. The focal length is 24.702 mm at f/3.6, with a half field of
42.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.167 | 1.7 | 1.80458 / 25.5 | element 1 |
| 2 | 50.917 | 9.5 | 1.5186 / 69.9 | element 2 |
| 3 | -50919.199 | 0.1 | air |  |
| 4 | 46.295 | 5.5 | 1.7481 / 52.3 | element 3 |
| 5 | 111.67 | 1.2 | air |  |
| 6 | 291.734 | 1.3 | 1.78797 / 47.5 | element 4, asphere |
| 7 | 14.339 | 5 | air |  |
| 8 | -911.74 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 16.815 | 4.4 | 1.64831 / 33.7 | element 6 |
| 10 | -64.186 | 2.3658 | air |  |
| 11 | -24.775 | 1.3 | 1.7481 / 52.3 | element 7 |
| 12 | 29.316 | 2.6 | 1.80458 / 25.5 | element 8 |
| 13 | -135.743 | 16.1207 | air |  |
| 14 | 44.43 | 3.5 | 1.51835 / 60.3 | element 9 |
| 15 | -40.585 | 0.1 | air |  |
| 16 | 25.006 | 5 | 1.51454 / 54.6 | element 10 |
| 17 | -27.537 | 1.5 | 1.80384 / 33.9 | element 11 |
| 18 | 196.54 | 11.6342 | air |  |
| 19 | 45.381 | 4 | 1.5168 / 64.1 | element 12 |
| 20 | -40.087 | 0.5 | air |  |
| 21 | -721.357 | 2.1 | 1.79504 / 28.6 | element 13 |
| 22 | 14.841 | 8 | 1.61293 / 37 | element 14 |
| 23 | -33.726 | 2.0064 | air |  |
| 24 | -16.321 | 1.5 | 1.78797 / 47.5 | element 15 |
| 25 | -28.703 | 37.998642 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 6 | 0 | 1.181E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7021 | mm | 0.0988 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9994 | mm | 0.152 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13, 18, 23 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

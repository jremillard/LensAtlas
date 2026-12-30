# Camera lens, 17 elements, 34.31 mm, f/1.45

- lens: US10712524B2/example-1
- source: US10712524B2
- example: Example 1, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 34.31
- f_number: 1.45
- half_field_deg: 32.24
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus
including same". It has 17 elements and 2 aspheric surfaces. The focal length is 34.31 mm at f/1.45,
with a half field of 32.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.638 | 3.65 | 1.58313 / 59.4 | element 1 |
| 2 | 27.99 | 10.97 | air | asphere |
| 3 | -300.298 | 2 | 1.48749 / 70.2 | element 2 |
| 4 | 47.192 | 3.85 | air |  |
| 5 | 191.015 | 4.6 | 1.91082 / 35.3 | element 3 |
| 6 | -97.757 | 3.9 | air |  |
| 7 | -45.409 | 1.84 | 1.5927 / 35.3 | element 4 |
| 8 | 122.533 | 2.85 | air |  |
| 9 | 61.121 | 8 | 1.883 / 40.8 | element 5 |
| 10 | -78.649 | 0.15 | air |  |
| 11 | -1091.422 | 7.15 | 1.43387 / 95.1 | element 6 |
| 12 | -37.396 | 0.01 | 1.5 / 45 | element 7 |
| 13 | -37.462 | 1.8 | 1.673 / 38.1 | element 8 |
| 14 | -105.779 | 7.25 | air |  |
| 15 | 41.729 | 5.51 | 1.91082 / 35.3 | element 9 |
| 16 | 8447.144 | 0.6 | air |  |
| 17 | 154.585 | 4.4 | 1.59349 / 67 | element 10 |
| 18 | -65.857 | 1.56 | 1.738 / 32.3 | element 11 |
| 19 | 29.779 | 5.83 | air |  |
| 20 | infinity | 7.13 | air | stop |
| 21 | -22.3 | 4.25 | 1.497 / 81.5 | element 12 |
| 22 | -17.289 | 0.02 | 1.5 / 45 | element 13 |
| 23 | -17.302 | 1.5 | 1.69895 / 30.1 | element 14 |
| 24 | -52.827 | 0.19 | air |  |
| 25 | 93.554 | 7.4 | 1.59522 / 67.7 | element 15 |
| 26 | -33.188 | 0 | 2.19192 / 11.2 | element 16 |
| 27 | -33.188 | 0.15 | air |  |
| 28 | -100.115 | 4.43 | 1.854 / 40.4 | element 17, asphere |
| 29 | -41.598 | 39.006259 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.78328E-06 | -2.4407E-09 | -1.84376E-12 | 1.12712E-15 | -9.41946E-18 |
| 28 | 0 | -7.39139E-06 | 1.74471E-09 | -2.63497E-11 | 7.34882E-14 | -8.94415E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.31 | mm | 0.137 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.01 | mm | 0.156 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 14 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

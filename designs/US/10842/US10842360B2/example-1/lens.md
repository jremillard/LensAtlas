# Camera lens, 10 elements, 1.442 mm

- lens: US10842360B2/example-1
- source: US10842360B2
- example: Example 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.442
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 1.442 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9142 | 0.4 | 1.81078 / 40.88 | element 1, asphere |
| 2 | 1.0606 | 0.84 | air | asphere |
| 3 | -18.377 | 0.5 | 2.01169 / 28.27 | element 2 |
| 4 | 2.634 | 1.2 | 1.85504 / 23.78 | element 3 |
| 5 | -8.532 | 0.21 | air |  |
| 6 | infinity | 0.3 | 1.523 / 65.13 |  |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 0.11 | air | stop |
| 9 | infinity | 0.35 | 1.65425 / 58.55 | element 4 |
| 10 | -35.645 | 0.72 | air |  |
| 11 | infinity | 0.4 | 2.01169 / 28.27 | element 5 |
| 12 | 9.972 | 0.78 | 1.80642 / 34.97 | element 6 |
| 13 | -3.375 | 0.08 | air |  |
| 14 | 24.688 | 0.9 | 1.73234 / 54.68 | element 7 |
| 15 | -2.782 | 0.53 | 1.93429 / 18.9 | element 8 |
| 16 | -5.625 | 1.2453 | air |  |
| 17 | 3.375 | 1.3 | 1.73234 / 54.68 | element 9 |
| 18 | -3.375 | 0.35 | 2.01169 / 28.27 | element 10 |
| 19 | 8.042 | 0.856 | air |  |
| 20 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.4 | 1.507 / 63.26 |  |
| 22 | infinity | -0.015926 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.803790546 | 7.54607261E-04 | 5.60340795E-04 | -1.85655955E-04 |
| 2 | -0.113771745 | 2.51411174E-03 | -7.25176861E-04 | 4.59260377E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4421 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

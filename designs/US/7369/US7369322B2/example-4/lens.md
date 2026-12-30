# Camera lens, 12 elements, 5.944 mm, f/3.34

- lens: US7369322B2/example-4
- source: US7369322B2
- example: Example 4, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.944
- f_number: 3.34
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system and image pickup
apparatus". It has 12 elements and 5 aspheric surfaces. The focal length is 5.944 mm at f/3.34.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 351.165 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 6.797 | 2.565 | air | asphere |
| 3 | infinity | 6.546 | 1.84666 / 23.78 |  |
| 4 | infinity | 5.722 | air |  |
| 5 | 40.391 | 1.447 | 1.497 / 81.61 | element 2 |
| 6 | -15.211 | 0.1 | air |  |
| 7 | 12.74 | 0.6 | 1.84666 / 23.78 | element 3 |
| 8 | 7.254 | 1.743 | 1.883 / 40.8 | element 4 |
| 9 | -294.605 | 0.637 | air |  |
| 10 | -20.503 | 0.6 | 1.883 / 40.8 | element 5 |
| 11 | 13.04 | 0.441 | air |  |
| 12 | -88.155 | 1.315 | 1.84666 / 23.78 | element 6 |
| 13 | -5.268 | 0.6 | 1.883 / 40.8 | element 7 |
| 14 | -3386.97 | 0.3 | air |  |
| 15 | infinity | 6.115 | air | stop |
| 16 | 17.803 | 2.21 | 1.58913 / 61.24 | element 8, asphere |
| 17 | -9.353 | 0.1 | air |  |
| 18 | 20.547 | 2.283 | 1.497 / 81.61 | element 9 |
| 19 | -8.786 | 0.6 | 1.84666 / 23.78 | element 10 |
| 20 | -46.224 | 5.357 | air |  |
| 21 | 30.062 | 0.85 | 1.6028 / 28.3 | element 11, asphere |
| 22 | 7.837 | 1.969 | air | asphere |
| 23 | 164.68 | 2.198 | 1.6028 / 28.3 | element 12, asphere |
| 24 | -11.057 | 3.401 | air |  |
| 25 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.507933 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.10989E-04 | -5.45204E-06 | 3.83127E-08 | -3.88721E-09 |
| 16 | 0 | -1.94994E-04 | -4.16737E-06 | 4.03009E-07 | -1.22878E-08 |
| 21 | 0 | 3.50328E-04 | 2.0476E-06 | 3.61188E-07 | 0 |
| 22 | 0 | 6.13304E-04 | -1.91427E-06 | 7.48724E-07 | 0 |
| 23 | 0 | -1.44805E-04 | 1.40616E-06 | -6.15318E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.944 | mm | 0.0238 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 9, 15, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

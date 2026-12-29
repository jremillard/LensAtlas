# Zoom lens, 7 elements, 29.02 mm, f/4.63

- lens: US5864435A/table-10
- source: US5864435A
- example: Table 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.02
- f_number: 4.63
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Compact wide-angle zoom lens". It has 7
elements and 4 aspheric surfaces. The focal length is 29.02 mm at f/4.63, with a half field of 22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.793 | 1.42 | 1.805 / 32.77 | element 1, asphere |
| 2 | 204.891 | 0.42 | air | asphere |
| 3 | 57.284 | 1.1 | 1.80029 / 47.97 | element 2 |
| 4 | 24.752 | 2.39 | 1.485 / 64.38 | element 3 |
| 5 | -28.25 | 1.71 | air |  |
| 6 | 50 | 2.96 | 1.55 / 63.08 | element 4 |
| 7 | -10.014 | 0.8 | air |  |
| 8 | infinity | 7.17 | air | stop |
| 9 | -61.731 | 1.8 | 1.4902 / 57.49 | element 5, asphere |
| 10 | -973.41 | 0.4 | air | asphere |
| 11 | -7836.991 | 1.85 | 1.61018 / 36.98 | element 6 |
| 12 | -37.179 | 3.27 | air |  |
| 13 | -7.584 | 1.1 | 1.805 / 43.94 | element 7 |
| 14 | -25.266 | 10.074943 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.42332047 | 7.7553659E-05 | 2.2604618E-06 | -3.9610842E-08 | -9.4979943E-10 |
| 2 | 0.0007357 | 3.5121499E-04 | 5.0522535E-06 | 4.3382877E-08 | -1.5649E-09 |
| 9 | -0.10694409 | 1.8984713E-04 | 2.5882822E-06 | -6.2083803E-08 | 5.8822874E-10 |
| 10 | -0.00316279 | 2.5735711E-05 | 7.495504E-07 | -8.0105852E-09 | 3.2724826E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.02 | mm | 0.116 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

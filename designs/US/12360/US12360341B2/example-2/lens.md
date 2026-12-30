# Camera lens, 7 elements, 26.05 mm, f/2.87

- lens: US12360341B2/example-2
- source: US12360341B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.05
- f_number: 2.87
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera, and portable information
terminal apparatus". It has 7 elements and 3 aspheric surfaces. The focal length is 26.05 mm at
f/2.87, with a half field of 28.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.017 | 2.97 | 1.8322 / 40.1 | element 1, asphere |
| 2 | 21.619 | 0.1 | air |  |
| 3 | 14.655 | 0.8 | 1.7847 / 26.29 | element 2 |
| 4 | 7.523 | 2.3 | air |  |
| 5 | -34.143 | 0.6 | 1.64769 / 33.79 | element 3 |
| 6 | 10.509 | 2.03 | 1.883 / 40.76 | element 4 |
| 7 | -198.626 | 1.2 | air |  |
| 8 | infinity | 1.21 | air | stop |
| 9 | 31.757 | 2.26 | 1.883 / 40.76 | element 5 |
| 10 | -13.329 | 0.6 | 1.62588 / 35.7 | element 6 |
| 11 | 48.214 | 0.84 | air |  |
| 12 | -18 | 1 | 1.9027 / 31 | element 7, asphere |
| 13 | -20.113 | 14.89 | air | asphere |
| 14 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.75063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.54224E-05 | -4.66804E-08 | -1.1066E-08 | 8.24552E-11 | -1.19318E-12 |
| 12 | 0 | 3.45703E-04 | 0 | 0 | 0 | 0 |
| 13 | 0 | 3.69614E-04 | -4.24378E-07 | 5.77254E-08 | -1.22381E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.05 | mm | 0.104 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Half of the picture diagonal: 14.2 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

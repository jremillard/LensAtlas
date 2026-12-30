# Zoom lens, 7 elements, 4.75 mm, f/2.89

- lens: US7593166B2/example-i-lens-table-2
- source: US7593166B2
- example: Example I lens table 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.89
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 mm at f/2.89, with a half field
of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.201 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.66439 | 1 | 1.9 / 34.5 | element 1 |
| 2 | 5.40084 | 1.8811 | air | asphere |
| 3 | 10.4455 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 19.1389 | 14.1997 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.30187 | 2.1 | 1.80359 / 40.8 | element 3, asphere |
| 7 | 9.00636 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.8022 | 0.4769 | air |  |
| 9 | 16.87118 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 10 | -5.82973 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -14.99537 | 2.7689 | air |  |
| 12 | 34.991 | 1.52 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -18.48471 | 4.7002 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.899802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.12925 | 5.48369E-04 | 7.72611E-06 | -2.64321E-07 | -3.19936E-08 | 2.34491E-09 | -3.96504E-11 |
| 3 | 0 | 1.068E-04 | 4.43655E-06 | -4.86355E-07 | 8.76126E-09 | 4.36507E-10 | -1.15222E-11 |
| 6 | -0.197189 | -2.66278E-04 | -1.92462E-05 | 3.71578E-06 | -3.91119E-07 | 0 | 0 |
| 12 | 0 | -1.62384E-04 | -1.51084E-05 | -1.23048E-06 | 0 | 0 | 0 |
| 13 | 0 | 1.15749E-04 | -2.32409E-05 | -1.12886E-06 | 8.83729E-09 | 1.6335E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.89984 | mm | 0.006 | printed | lens table of Example I lens table 2 in text.md |
| ih | image height of the chief ray, magnitude | 38.201 deg | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

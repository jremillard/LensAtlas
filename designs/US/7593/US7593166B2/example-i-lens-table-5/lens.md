# Zoom lens, 7 elements, 4.75 mm, f/2.88

- lens: US7593166B2/example-i-lens-table-5
- source: US7593166B2
- example: Example I lens table 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.88
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 mm at f/2.88, with a half field
of 38.19 degrees.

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
- Half field: 38.1872 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.96803 | 1 | 2.0114 / 39.5 | element 1 |
| 2 | 5.1439 | 1.983 | air | asphere |
| 3 | 8.48818 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 12.11534 | 13.6977 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.6705 | 2.1 | 1.883 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 19.35685 | 0.4 | 1.847 / 23.8 | element 5 |
| 10 | 17.99911 | 1.1441 | 1.70182 / 55.1 | element 6 |
| 11 | -14.69344 | 2.7747 | air |  |
| 12 | 19.7252 | 1.52 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -42.18457 | 4.4073 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.891883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.48292 | 2.00953E-03 | -3.30942E-05 | 1.24549E-06 | -5.4188E-08 | 1.67552E-09 | -1.85749E-11 |
| 3 | 0 | 1.087E-04 | -2.7907E-06 | -1.43493E-07 | 7.79042E-09 | -1.15456E-10 | 1.05334E-12 |
| 6 | -0.217125 | -2.75317E-04 | -4.74567E-07 | -6.21732E-07 | 1.78573E-08 | 0 | 0 |
| 12 | 0 | -2.15884E-04 | -1.2625E-05 | 1.61643E-07 | 0 | 0 | 0 |
| 13 | 0 | 1.57166E-05 | -4.52204E-05 | 3.51251E-06 | -1.85418E-07 | 4.11986E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.89195 | mm | 0.006 | printed | lens table of Example I lens table 5 in text.md |
| ih | image height of the chief ray, magnitude | 38.1872 deg | 3.6 | mm | 0.072 | printed | lens table of Example I lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

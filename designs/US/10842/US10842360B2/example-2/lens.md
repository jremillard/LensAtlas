# Camera lens, 10 elements, 1.451 mm

- lens: US10842360B2/example-2
- source: US10842360B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.451
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 1.451 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2321 | 0.4171 | 1.88815 / 40.76 | element 1, asphere |
| 2 | 1.2533 | 0.8296 | air | asphere |
| 3 | -9.4906 | 0.6585 | 1.88815 / 40.76 | element 2 |
| 4 | 5.6876 | 0.6453 | 1.81264 / 25.42 | element 3 |
| 5 | -7.4996 | 0.81862 | air |  |
| 6 | infinity | 0.3 | 1.523 / 65.13 |  |
| 7 | infinity | 0.0381 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | infinity | 0.4172 | 1.65425 / 58.55 | element 4 |
| 10 | -24.891 | 0.54828 | air |  |
| 11 | -15 | 0.4 | 1.85694 / 30.05 | element 5 |
| 12 | 2.8146 | 1.0659 | 1.82017 / 46.62 | element 6 |
| 13 | -3.1609 | 0.088 | air |  |
| 14 | 10.5207 | 1.0119 | 1.69401 / 54.82 | element 7 |
| 15 | 4.2838 | 1.2275 | 1.85646 / 40.78 | element 8 |
| 16 | -9.3472 | 0.1 | air |  |
| 17 | 5.6938 | 0.8964 | 1.6052 / 65.44 | element 9 |
| 18 | -3.0462 | 0.7121 | 1.86784 / 22.73 | element 10 |
| 19 | 17.1028 | 1.1554 | air |  |
| 20 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.4 | 1.507 / 63.26 |  |
| 22 | infinity | 0.0045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.00208993267 | 9.74800028E-03 | 9.85707847E-04 | -5.13568231E-05 |
| 2 | -0.00335531252 | 7.48405269E-03 | -1.062833E-04 | 4.94990559E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4507 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.

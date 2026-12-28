# Camera lens, 10 elements, 1.46 mm

- lens: US10842360B2/example-3
- source: US10842360B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.46
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 1.46 mm.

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
| 1 | 2.9263 | 0.4 | 1.81078 / 40.88 | element 1, asphere |
| 2 | 1.2054 | 0.9796 | air | asphere |
| 3 | -7.3704 | 0.6415 | 1.83932 / 37.16 | element 2 |
| 4 | 1.6853 | 0.6453 | 1.81264 / 25.42 | element 3 |
| 5 | -6.9478 | 0.21 | air |  |
| 6 | infinity | 0.3005 | 1.523 / 65.13 |  |
| 7 | infinity | 0.035 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | infinity | 0.4131 | 1.65425 / 58.55 | element 4 |
| 10 | -164.0304 | 1.1016 | air |  |
| 11 | -20.1282 | 0.2365 | 1.86784 / 22.73 | element 5 |
| 12 | 5.5162 | 1.7651 | 1.82017 / 46.62 | element 6 |
| 13 | -3.6175 | 0.088 | air |  |
| 14 | 7.2261 | 1.1525 | 1.77621 / 49.6 | element 7 |
| 15 | -2.9888 | 0.9805 | 1.83945 / 42.73 | element 8 |
| 16 | -10.9452 | 0.1 | air |  |
| 17 | 4.2852 | 1.5047 | 1.51825 / 64.14 | element 9 |
| 18 | -4.8107 | 1.1924 | 1.93429 / 18.9 | element 10 |
| 19 | 19.3003 | 0.6302 | air |  |
| 20 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 21 | infinity | 0.4 | 1.507 / 63.26 |  |
| 22 | infinity | 0.0221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.000465442077 | 5.52805689E-03 | 2.95541293E-03 | -6.30538863E-05 |
| 2 | -0.0198036726 | 7.87414302E-03 | -1.01405214E-02 | 1.35815047E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4595 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.

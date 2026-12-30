# Camera lens, 11 elements, 9.54 mm, f/2.07

- lens: US6661458B1/example-1
- source: US6661458B1
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.54
- f_number: 2.07
- half_field_deg: 29.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus and image pickup
apparatus system". It has 11 elements and 2 aspheric surfaces. The focal length is 9.54 mm at
f/2.07, with a half field of 29.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.865 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6051 | 2 | 1.72825 / 28.46 | element 1 |
| 2 | 29.5202 | 2.474 | air |  |
| 3 | 30.6986 | 7.9296 | 1.48749 / 70.23 | element 2 |
| 4 | -151.2076 | 0.3 | air |  |
| 5 | 23.0776 | 4.2147 | 1.48749 / 70.23 | element 3 |
| 6 | 53.5565 | 1.0365 | air |  |
| 7 | 122.9534 | 1.2 | 1.741 / 52.64 | element 4, asphere |
| 8 | 9.2118 | 7.0697 | air |  |
| 9 | -16.2954 | 1.1 | 1.62299 / 58.16 | element 5 |
| 10 | 72.0218 | 0.15 | air |  |
| 11 | 35.5144 | 2.5944 | 1.84666 / 23.78 | element 6 |
| 12 | -65.9904 | 18.4313 | air |  |
| 13 | infinity | 4.598 | air | stop |
| 14 | 12.3071 | 2.7945 | 1.48749 / 70.23 | element 7, asphere |
| 15 | -1098.3117 | 8.4624 | air |  |
| 16 | 35.9276 | 0.8 | 1.76182 / 26.52 | element 8 |
| 17 | 12.6255 | 1.5381 | air |  |
| 18 | 51.4623 | 2.1957 | 1.48749 / 70.23 | element 9 |
| 19 | -29.7927 | 0.15 | air |  |
| 20 | 15.1018 | 3.6681 | 1.7725 / 49.6 | element 10 |
| 21 | -49.8781 | 2.9257 | 1.84666 / 23.78 | element 11 |
| 22 | 64.2107 | 12.2409 | air |  |
| 23 | infinity | 0.3888 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.8748 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.3888 | air |  |
| 26 | infinity | 0.3645 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.997613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.72514E-05 | -1.2301E-07 | 1.00234E-10 | -5.04667E-14 |
| 14 | -0.55584 | -2.90823E-05 | 2.06079E-07 | -3.83163E-09 | 1.7196E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.54 | mm | 0.0382 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 6, 12, 13, 17, 22 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

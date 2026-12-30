# Reproduction lens for a close object, 12 elements, 55.37 mm, magnification 0.2, NA 0.04

- lens: US10162163B2/table-15
- source: US10162163B2
- example: TABLE-US-00015 in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 55.37
- numerical_aperture: 0.04
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 12 elements and 11 aspheric
surfaces. The focal length is 55.37 mm, the magnification -0.2 and the numerical aperture on the
side of the object 0.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.1268 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.04.
- Field: object heights up to 49.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.107 | 17.36 | 1.91082 / 35.25 | element 1 |
| 2 | -211.459 | 29.43 | air |  |
| 3 | 77.946 | 11.83 | 1.91082 / 35.25 | element 2 |
| 4 | 164.873 | 21.87 | air |  |
| 5 | 52.979 | 4.27 | 1.53366 / 55.96 | element 3, asphere |
| 6 | 12.181 | 5.28 | air |  |
| 7 | -101.652 | 4.45 | 1.53366 / 55.96 | element 4, asphere |
| 8 | -48.773 | 2.58 | air | asphere |
| 9 | 18.213 | 1.5 | 1.71520 / 29.53 | element 5 |
| 10 | 10.655 | 7.55 | air |  |
| 11 | infinity | -0.03 | air | stop |
| 12 | 44.133 | 3.17 | 1.53366 / 55.96 | element 6, asphere |
| 13 | -13.343 | 0.4 | air | asphere |
| 14 | -15.701 | 1.5 | 1.72066 / 34.42 | element 7 |
| 15 | 95.296 | 3.31 | 1.61800 / 63.33 | element 8 |
| 16 | -17.999 | 2.9 | air |  |
| 17 | 24.221 | 4.38 | 1.49700 / 81.61 | element 9, asphere |
| 18 | 259.803 | 4.14 | air | asphere |
| 19 | 16.111 | 3.02 | 1.59551 / 39.24 | element 10 |
| 20 | 24.765 | 3.7 | air |  |
| 21 | -28.270 | 3.66 | 1.53366 / 55.96 | element 11, asphere |
| 22 | -30.000 | 5.42 | air | asphere |
| 23 | 27.481 | 5 | 1.53366 / 55.96 | element 12, asphere |
| 24 | 12.238 | 3 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.31309E-05 | 0 | 0 |
| 7 | 0 | 1.4805E-06 | 0 | 0 |
| 8 | 0 | 4.25733E-06 | 0 | 0 |
| 12 | 0 | -9.21321E-07 | 3.53938E-08 | 0 |
| 13 | -0.493 | -3.79073E-06 | -3.10354E-07 | 0 |
| 17 | 0 | 4.16918E-05 | -6.83531E-08 | 0 |
| 18 | 0 | 2.16273E-06 | -4.8936E-08 | 0 |
| 21 | 0 | 1.1481E-05 | 0 | 0 |
| 22 | 0 | 1.28351E-04 | 4.95827E-07 | 0 |
| 23 | 0 | -2.65185E-04 | 4.28039E-07 | 0 |
| 24 | 0 | -3.82953E-04 | 1.01724E-06 | -5.17604E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.37 | mm | 0.221 | printed | TABLE-US-00015 or the text next to it |
| m | magnification |  | -0.2 |  | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 124 | mm | 0.744 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | -3489.1 | mm | 20.9 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | -46.7 | mm | 0.28 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it.
- TABLE-US-00024 prints rounded values for this example: working distance 30 mm, object height 50.5
  mm, diameter of the stop 10.2 mm, greatest angle of a central ray at the image 22.1 degrees. This
  file gives 30.13, 49.75, 10.42 (filled by the rays at the printed numerical aperture) and 21.9.

# Reproduction lens for a close object, 11 elements, 12.64 mm, magnification 0.7, NA 0.18

- lens: US10162163B2/table-18
- source: US10162163B2
- example: TABLE-US-00018 in text.md
- type: reproduction lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.64
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 11 elements and 10 aspheric
surfaces. The focal length is 12.64 mm, the magnification -0.7 and the numerical aperture on the
side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.1182 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: object heights up to 7.0286.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.415 | 3.82 | 1.75520 / 27.51 | element 1 |
| 2 | 2027.159 | 7.82 | air |  |
| 3 | 77.031 | 4.29 | 1.75520 / 27.51 | element 2 |
| 4 | -284.348 | 2.68 | air |  |
| 5 | -20.023 | 1.45 | 1.63980 / 34.46 | element 3 |
| 6 | 56.991 | 0.1 | air |  |
| 7 | 17.913 | 4.7 | 1.49700 / 81.61 | element 4 |
| 8 | -21.946 | 1.7 | air | asphere |
| 9 | 14.738 | 2.69 | 1.71700 / 47.92 | element 5 |
| 10 | -281.995 | 0.73 | 1.69895 / 30.13 | element 6 |
| 11 | 36.280 | 0.82 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | -34.654 | 0.7 | 1.68893 / 31.07 | element 7 |
| 14 | 10.551 | 0.1 | air | asphere |
| 15 | 9.913 | 4.39 | 1.49700 / 81.54 | element 8, asphere |
| 16 | -23.929 | 0.1 | air | asphere |
| 17 | infinity | 15 | 1.84666 / 23.78 | filter or cover glass |
| 18 | infinity | 0.13 | air |  |
| 19 | 13.672 | 3.04 | 1.76182 / 26.52 | element 9, asphere |
| 20 | -24.009 | 0.44 | air | asphere |
| 21 | -49.111 | 0.76 | 1.53368 / 55.90 | element 10, asphere |
| 22 | 10.855 | 3.72 | air | asphere |
| 23 | -7.526 | 0.71 | 1.53368 / 55.90 | element 11, asphere |
| 24 | 53.957 | 1.01 | air | asphere |
| 25 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -3.192 | 7.1392E-07 | 0 | 0 |
| 14 | 0 | 3.25419E-05 | 0 | 0 |
| 15 | -0.579 | 5.93467E-05 | 0 | 0 |
| 16 | 0 | 6.72038E-05 | 0 | 0 |
| 19 | 0 | 1.76259E-08 | -4.17456E-07 | 0 |
| 20 | 0 | 1.01402E-08 | 1.04686E-06 | 0 |
| 21 | 0 | 8.27455E-08 | 3.38041E-06 | 8.33125E-09 |
| 22 | 0 | 1.41816E-08 | -1.86899E-06 | 1.0651E-07 |
| 23 | 0 | -2.06017E-03 | 1.13032E-04 | -1.71376E-06 |
| 24 | 0 | -2.17095E-03 | 8.98014E-05 | -1.1536E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.64 | mm | 0.0506 | printed | TABLE-US-00018 or the text next to it |
| m | magnification |  | -0.7 |  | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 40.9 | mm | 0.245 | printed | TABLE-US-00024 |
| f_element10 | focal length of element 10 in air |  | -16.6 | mm | 0.0996 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | -12.3 | mm | 0.0738 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it.
- TABLE-US-00024 prints rounded values for this example: working distance 30.1 mm, object height 7
  mm, diameter of the stop 10.5 mm, greatest angle of a central ray at the image 22.8 degrees. This
  file gives 30.12, 7.03, 10.46 (filled by the rays at the printed numerical aperture) and 22.9.

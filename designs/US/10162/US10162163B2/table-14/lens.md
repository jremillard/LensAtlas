# Reproduction lens for a close object, 12 elements, 49.78 mm, magnification 0.09, NA 0.03

- lens: US10162163B2/table-14
- source: US10162163B2
- example: TABLE-US-00014 in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.78
- numerical_aperture: 0.03
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 12 elements and 10 aspheric
surfaces. The focal length is 49.78 mm, the magnification -0.09 and the numerical aperture on the
side of the object 0.03.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.0108 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.03.
- Field: object heights up to 49.3333.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.35 | 1.91082 / 35.25 | element 1 |
| 2 | -177.355 | 0.5 | air |  |
| 3 | 60.000 | 20 | 1.91082 / 35.25 | element 2 |
| 4 | 81.611 | 47.01 | air |  |
| 5 | 42.059 | 4.5 | 1.70154 / 41.24 | element 3 |
| 6 | 7.944 | 5.86 | air |  |
| 7 | -12.458 | 4.5 | 1.53366 / 55.96 | element 4, asphere |
| 8 | -11.677 | 4.41 | air | asphere |
| 9 | 81.074 | 4.44 | 1.72047 / 34.71 | element 5 |
| 10 | 30.000 | 1.15 | air |  |
| 11 | infinity | 0.97 | air | stop |
| 12 | -69.825 | 2.38 | 1.53366 / 55.96 | element 6, asphere |
| 13 | -11.548 | 0.4 | air | asphere |
| 14 | -21.780 | 1 | 1.72047 / 34.71 | element 7 |
| 15 | 95.296 | 4.35 | 1.61800 / 63.33 | element 8 |
| 16 | -15.778 | 0.1 | air |  |
| 17 | 11.402 | 6.11 | 1.49700 / 81.61 | element 9, asphere |
| 18 | -26.716 | 1.68 | air | asphere |
| 19 | 730.497 | 1.52 | 1.59551 / 39.24 | element 10 |
| 20 | 10.040 | 2.2 | air |  |
| 21 | 44.121 | 3.16 | 1.53366 / 55.96 | element 11, asphere |
| 22 | -30.000 | 0.1 | air | asphere |
| 23 | 15.668 | 5 | 1.53366 / 55.96 | element 12, asphere |
| 24 | 15.355 | 3 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 4.02938E-04 | 0 | 0 |
| 8 | 0 | 4.37562E-04 | 0 | 0 |
| 12 | 0 | 2.09449E-04 | -6.92868E-06 | 0 |
| 13 | 1.107 | 1.51973E-04 | -1.58258E-06 | 0 |
| 17 | 0 | -1.72712E-04 | -1.05905E-06 | 0 |
| 18 | 0 | -1.49408E-04 | 3.17757E-07 | 0 |
| 21 | 0 | -1.41009E-04 | 0 | 0 |
| 22 | 0 | 2.6422E-05 | 2.10643E-06 | 0 |
| 23 | 0 | 2.35045E-05 | 2.12734E-06 | 0 |
| 24 | 0 | 5.61865E-05 | -1.25386E-06 | 2.32822E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.78 | mm | 0.199 | printed | TABLE-US-00014 or the text next to it |
| m | magnification |  | -0.09 |  | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 194.7 | mm | 1.17 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | 34 | mm | 0.204 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | 316.1 | mm | 1.9 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it.
- TABLE-US-00024 prints rounded values for this example: working distance 30 mm, object height 50.5
  mm, diameter of the stop 9.6 mm, greatest angle of a central ray at the image 9.9 degrees. This
  file gives 31.01, 49.33, 10.62 (filled by the rays at the printed numerical aperture) and 9.7.

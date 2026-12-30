# Microscope objective for a close object, 12 elements, 15.3 mm, magnification 1.4, NA 0.17

- lens: US9151937B2/table-52
- source: US9151937B2
- example: TABLE-US-00052 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.3
- numerical_aperture: 0.17
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 15.3 mm, the magnification
-1.4 and the numerical aperture on the side of the object 0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.8005 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.17.
- Field: object heights up to 3.5143.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.478 | 3.2 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -38.560 | 2.65 | air | asphere |
| 3 | -19.565 | 3.38 | 1.65412 / 39.68 | element 2 |
| 4 | 30.186 | 0.21 | air |  |
| 5 | 19.873 | 4.5 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -18.633 | 0.1 | air |  |
| 7 | 10.628 | 4.21 | 1.49700 / 81.61 | element 4 |
| 8 | 212.692 | 0.1 | air | asphere |
| 9 | 24.897 | 3.19 | 1.61800 / 63.33 | element 5 |
| 10 | -30.693 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 12.401 | 0.9 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 55.667 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 7.805 | 1.84 | 1.61800 / 63.33 | element 8 |
| 15 | 10.579 | 0.3 | air |  |
| 16 | 6.428 | 4.02 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -23.103 | 1.57 | air | asphere |
| 18 | -110.480 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 6.147 | 6.35 | air | asphere |
| 20 | 17.957 | 3.44 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -9.569 | 2.94 | air | asphere |
| 22 | -11.357 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 14.587 | 11.7 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.61716E-05 | 0 |
| 2 | 0 | 5.97222E-05 | 0 |
| 5 | -0.834 | -2.83924E-06 | 0 |
| 8 | 0 | 1.05701E-04 | 0 |
| 16 | -0.579 | -6.90189E-05 | 0 |
| 17 | 0 | -5.47808E-05 | 0 |
| 18 | 0 | -4.86035E-04 | 0 |
| 19 | 0 | -5.42665E-04 | 0 |
| 20 | 0 | -3.04526E-04 | 0 |
| 21 | 0 | 2.66622E-05 | 0 |
| 22 | 0 | -2.09838E-04 | 0 |
| 23 | 0 | -6.85269E-04 | -2.12762E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.3 | mm | 0.0612 | printed | TABLE-US-00052 or the text next to it |
| m | magnification |  | -1.4 |  | 0.0056 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.58, 0.21 and 0.07 micrometers.

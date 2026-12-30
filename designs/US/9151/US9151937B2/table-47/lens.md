# Microscope objective for a close object, 12 elements, 8 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-47
- source: US9151937B2
- example: TABLE-US-00047 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 8 mm, the magnification -1.33
and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8121 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.186 | 3.31 | 1.84666 / 23.77 | element 1 |
| 2 | -15.475 | 0.51 | air | conic |
| 3 | -15.703 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.712 | 0.34 | air | asphere |
| 5 | 13.464 | 4.14 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -19.181 | 0.1 | air |  |
| 7 | 17.400 | 3.9 | 1.49700 / 81.61 | element 4 |
| 8 | -17.175 | 0.3 | air | asphere |
| 9 | 17.131 | 2.69 | 1.61800 / 63.33 | element 5 |
| 10 | -20.225 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 9.630 | 1.97 | air |  |
| 12 | infinity | 2.03 | air | stop |
| 13 | -26.870 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 7.211 | 2.12 | 1.61800 / 63.33 | element 8 |
| 15 | 28.975 | 4.8 | air |  |
| 16 | 14.848 | 5.21 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -15.080 | 3.09 | air | asphere |
| 18 | 17.473 | 2.77 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -177.281 | 4.94 | air | asphere |
| 20 | -18.091 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 24.560 | 1.58 | air | asphere |
| 22 | -15.011 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 19.931 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.086 | 0 |
| 3 | 0 | -2.15591E-05 |
| 4 | 0 | -1.47223E-04 |
| 5 | -0.289 | -1.86447E-04 |
| 8 | -1.39 | 1.40344E-06 |
| 16 | -0.579 | -6.4771E-05 |
| 17 | 0 | 1.29548E-05 |
| 18 | -0.598 | -1.563E-06 |
| 19 | 0 | -1.87807E-06 |
| 20 | 0 | 2.90468E-06 |
| 21 | 0 | -2.72835E-06 |
| 22 | 0 | 2.59014E-06 |
| 23 | 0 | -3.73844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.032 | printed | TABLE-US-00047 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00047 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.57, 0.17 and 0.19 micrometers.

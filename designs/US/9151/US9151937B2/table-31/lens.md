# Microscope objective for a close object, 12 elements, 6.48 mm, magnification 2, NA 0.2

- lens: US9151937B2/table-31
- source: US9151937B2
- example: TABLE-US-00031 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.48
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 6.48 mm, the magnification -2
and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20.9021 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.2.
- Field: object heights up to 2.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.255 | 1.4 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 49.454 | 0.1 | air | asphere |
| 3 | 15.934 | 1.56 | 1.49700 / 81.61 | element 2, asphere |
| 4 | 49.074 | 0.1 | air |  |
| 5 | 8.678 | 2.6 | 1.49700 / 81.61 | element 3 |
| 6 | 24.865 | 0.1 | air | asphere |
| 7 | 16.464 | 2.59 | 1.62041 / 60.29 | element 4 |
| 8 | -16.180 | 0.71 | 1.72047 / 34.71 | element 5 |
| 9 | 20.086 | 0.5 | air |  |
| 10 | infinity | -0.14 | air | stop |
| 11 | 16.335 | 0.77 | 1.90366 / 31.32 | element 6 |
| 12 | 4.955 | 2.54 | 1.62041 / 60.29 | element 7 |
| 13 | 13.367 | 0.1 | air |  |
| 14 | 8.375 | 3.54 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 12.841 | 5.26 | air | asphere |
| 16 | 18.465 | 1.08 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 20.987 | 1.6 | air | asphere |
| 18 | 17.258 | 3.54 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -13.619 | 2.16 | air | asphere |
| 20 | -7.110 | 0.8 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 6.864 | 4.38 | air | asphere |
| 22 | 38.244 | 1.35 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 40.675 | 1.79 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.39832E-05 | 0 |
| 2 | 0 | 2.63124E-05 | 0 |
| 3 | 1.034 | -8.38701E-05 | 0 |
| 6 | 0 | 2.34844E-04 | 0 |
| 14 | -0.579 | -1.6109E-04 | 0 |
| 15 | 0 | 9.62591E-05 | 0 |
| 16 | 0 | -2.20378E-04 | 0 |
| 17 | 0 | 1.44465E-04 | 0 |
| 18 | 0 | 5.22295E-05 | 0 |
| 19 | 0 | -1.67837E-04 | 0 |
| 20 | 0 | 2.06606E-04 | 0 |
| 21 | 0 | -1.79135E-04 | 0 |
| 22 | 0 | -1.13764E-04 | 0 |
| 23 | 0 | -6.19905E-04 | -1.16506E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.48 | mm | 0.0259 | printed | TABLE-US-00031 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 0.55, 1.21 and 0.47 micrometers.

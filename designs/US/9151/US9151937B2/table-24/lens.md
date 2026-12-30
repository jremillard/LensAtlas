# Microscope objective for a close object, 13 elements, 5.02 mm, magnification 2.2, NA 0.38

- lens: US9151937B2/table-24
- source: US9151937B2
- example: TABLE-US-00024 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.02
- numerical_aperture: 0.38
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 5.02 mm, the magnification
-2.2 and the numerical aperture on the side of the object 0.38.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8007 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.38.
- Field: object heights up to 2.2364.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.347 | 3.01 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -36.004 | 0.1 | air | asphere |
| 3 | -397.741 | 0.7 | 1.65412 / 39.68 | element 2 |
| 4 | 21.124 | 0.1 | air |  |
| 5 | 19.426 | 4.27 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -31.982 | 0.1 | air |  |
| 7 | 20.342 | 3.53 | 1.49700 / 81.61 | element 4 |
| 8 | -22.961 | 0.1 | air | asphere |
| 9 | -172.666 | 2.93 | 1.61800 / 63.33 | element 5 |
| 10 | -11.505 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 24.226 | 0.79 | air |  |
| 12 | infinity | 0.17 | air | stop |
| 13 | -243.374 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 9.660 | 3.41 | 1.61800 / 63.33 | element 8 |
| 15 | -43.351 | 0.1 | air |  |
| 16 | 11.180 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -10186.757 | 8.48 | air | asphere |
| 18 | 719.997 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 13.006 | 6.32 | air | asphere |
| 20 | 13.192 | 3.44 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -15.080 | 3.7 | air | asphere |
| 22 | -9.430 | 0.81 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 10.877 | 2.39 | air | asphere |
| 24 | -10.747 | 0.51 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -3339.876 | 1.95 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.00145E-05 | 0 |
| 2 | 0 | 4.66734E-05 | 0 |
| 5 | 0.699 | 2.24508E-05 | 0 |
| 8 | 0 | 8.05284E-05 | 0 |
| 16 | -0.579 | 7.50799E-06 | 0 |
| 17 | 0 | -8.03928E-05 | 0 |
| 18 | 0 | -2.62042E-04 | 0 |
| 19 | 0 | 2.02927E-08 | 0 |
| 20 | 0 | 1.22996E-05 | 0 |
| 21 | 0 | 1.31433E-04 | 0 |
| 22 | 0 | 1.29005E-10 | 0 |
| 23 | 0 | -8.96164E-11 | 0 |
| 24 | 0 | 3.63415E-11 | 0 |
| 25 | 0 | -8.06302E-04 | -6.85664E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02 | mm | 0.0201 | printed | TABLE-US-00024 or the text next to it |
| m | magnification |  | -2.2 |  | 0.0088 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 0.59, 0.27 and 0.3 micrometers.

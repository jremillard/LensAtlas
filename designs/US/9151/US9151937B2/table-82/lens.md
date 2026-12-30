# Microscope objective for a close object, 12 elements, 4.22 mm, magnification 2, NA 0.32

- lens: US9151937B2/table-82
- source: US9151937B2
- example: TABLE-US-00082 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.22
- numerical_aperture: 0.32
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 4.22 mm, the magnification -2
and the numerical aperture on the side of the object 0.32.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2.4945 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.32.
- Field: object heights up to 1.935.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.000 | 2.61 | 1.53368 / 55.90 | element 1 |
| 2 | -6.052 | 0.1 | air | asphere |
| 3 | 29.971 | 2.45 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -8.900 | 0.1 | air |  |
| 5 | -12.880 | 0.5 | 1.58364 / 30.30 | element 3 |
| 6 | 15.407 | 0.28 | air |  |
| 7 | 14.854 | 2.8 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -7.113 | 0.1 | air | asphere |
| 9 | 10.444 | 2.55 | 1.61800 / 63.33 | element 5 |
| 10 | -6.908 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 5.463 | 1.42 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | -10.334 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 16.417 | 2.68 | 1.61800 / 63.33 | element 8 |
| 15 | -7.780 | 0.05 | air |  |
| 16 | 12.572 | 3.57 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -7.222 | 1.66 | air | asphere |
| 18 | -222.930 | 0.5 | 1.58364 / 30.30 | element 10, asphere |
| 19 | 9.006 | 3.98 | air | asphere |
| 20 | 7.379 | 2.73 | 1.63490 / 23.88 | element 11, asphere |
| 21 | 40.501 | 5.73 | air |  |
| 22 | -6.000 | 0.5 | 1.53368 / 55.90 | element 12 |
| 23 | 11.000 | 2.01 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -1.05936E-11 | 0 |
| 3 | 0 | -3.54087E-04 | 0 |
| 7 | 0 | -4.91474E-04 | 0 |
| 8 | 0 | 2.22934E-04 | 0 |
| 16 | 0 | -5.25327E-04 | 0 |
| 17 | 0 | 1.12098E-04 | 0 |
| 18 | 0 | -1.70703E-05 | 0 |
| 19 | 0 | -4.89824E-04 | 0 |
| 20 | 0 | -3.06971E-04 | 0 |
| 23 | 0 | -1.00102E-03 | -4.7286E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00082 or the text next to it |
| m | magnification |  | -2 |  | 0.008 | printed | TABLE-US-00082 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.6, 0.21 and 0.1 micrometers.

# Microscope objective for a close object, 9 elements, 9.34 mm, magnification 1.04, NA 0.15

- lens: US9151937B2/table-8
- source: US9151937B2
- example: TABLE-US-00008 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.34
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 9 elements. The focal length is 9.34 mm, the magnification
-1.04 and the numerical aperture on the side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.0051 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.15.
- Field: object heights up to 4.7308.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 3.16 | 1.49700 / 81.61 | element 1 |
| 2 | -29.914 | 1.23 | air |  |
| 3 | 12.304 | 3.27 | 1.49700 / 81.61 | element 2 |
| 4 | 133.906 | 0.19 | air | asphere |
| 5 | 9.781 | 3.54 | 1.61800 / 63.33 | element 3 |
| 6 | -30.296 | 0.98 | 1.72047 / 34.71 | element 4 |
| 7 | 6.120 | 1.14 | air |  |
| 8 | infinity | 0.73 | air | stop |
| 9 | -13.763 | 0.7 | 1.90366 / 31.32 | element 5 |
| 10 | -552.475 | 1.65 | 1.61800 / 63.33 | element 6 |
| 11 | -30.000 | 0.1 | air |  |
| 12 | 7.964 | 2.99 | 1.49700 / 81.61 | element 7, asphere |
| 13 | 29.995 | 1.94 | air | asphere |
| 14 | 105.854 | 2.67 | 1.58364 / 30.30 | element 8, asphere |
| 15 | -9.793 | 5.72 | air | asphere |
| 16 | -5.613 | 0.7 | 1.53368 / 55.90 | element 9, asphere |
| 17 | 4970.723 | 3.7 | air | asphere |
| 18 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 19 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 7.06954E-05 | 0 |
| 12 | -0.579 | 3.23636E-08 | 0 |
| 13 | 0 | 1.99801E-05 | 0 |
| 14 | 0 | -5.42705E-04 | 0 |
| 15 | 0 | -1.29917E-05 | 0 |
| 16 | 0 | 4.43608E-04 | 0 |
| 17 | 0 | -7.74339E-04 | -4.96705E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.34 | mm | 0.0374 | printed | TABLE-US-00008 or the text next to it |
| m | magnification |  | -1.04 |  | 0.0042 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.13, 0.21 and 0.02 micrometers.

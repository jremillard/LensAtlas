# Microscope objective for a close object, 12 elements, -66.52 mm, magnification 1, NA 0.25

- lens: US9151937B2/table-3
- source: US9151937B2
- example: TABLE-US-00003 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -66.52
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements and 24 aspheric surfaces. The focal length is
-66.52 mm, the magnification -1 and the numerical aperture on the side of the object 0.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.25.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.287 | 3.82 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -8.002 | 0.24 | air | asphere |
| 3 | -41.811 | 1.65 | 1.53368 / 55.90 | element 2, asphere |
| 4 | -5.934 | 0.1 | air | asphere |
| 5 | 5.062 | 1.71 | 1.63490 / 23.88 | element 3, asphere |
| 6 | 2.521 | 2.46 | air | asphere |
| 7 | -5.494 | 1.55 | 1.53368 / 55.90 | element 4, asphere |
| 8 | -8.447 | 0.84 | air | asphere |
| 9 | -19.714 | 1.55 | 1.61417 / 25.64 | element 5, asphere |
| 10 | 62.109 | 0.3 | air | asphere |
| 11 | 8.611 | 1.45 | 1.53368 / 55.90 | element 6, asphere |
| 12 | 83.241 | 0.1 | air | asphere |
| 13 | infinity | 0.1 | air | stop |
| 14 | -83.241 | 1.45 | 1.53368 / 55.90 | element 7, asphere |
| 15 | -8.611 | 0.3 | air | asphere |
| 16 | -62.109 | 1.55 | 1.61417 / 25.64 | element 8, asphere |
| 17 | 19.714 | 0.84 | air | asphere |
| 18 | 8.447 | 1.55 | 1.53368 / 55.90 | element 9, asphere |
| 19 | 5.494 | 2.46 | air | asphere |
| 20 | -2.521 | 1.71 | 1.63490 / 23.88 | element 10, asphere |
| 21 | -5.062 | 0.1 | air | asphere |
| 22 | 5.934 | 1.65 | 1.53368 / 55.90 | element 11, asphere |
| 23 | 41.811 | 0.24 | air | asphere |
| 24 | 8.002 | 3.82 | 1.53368 / 55.90 | element 12, asphere |
| 25 | -24.287 | 10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -38.162 | 2.1664E-04 | -1.95771E-05 | 0 |
| 2 | 0.297 | 1.77235E-04 | 0 | 0 |
| 3 | 51.696 | -7.96667E-05 | 0 | 0 |
| 4 | -8.215 | 3.34614E-04 | -1.45043E-05 | 0 |
| 5 | -2.669 | -6.29227E-04 | 0 | 0 |
| 6 | -2.293 | -1.77915E-03 | 0 | 0 |
| 7 | -13.09 | 2.91976E-03 | -9.94891E-05 | 3.38774E-06 |
| 8 | -29.993 | 2.31315E-03 | -2.67174E-04 | 8.20378E-06 |
| 9 | -144.855 | -1.3012E-03 | -1.92446E-04 | 0 |
| 10 | -112.335 | -4.38857E-04 | 7.19917E-05 | 0 |
| 11 | -11.82 | -1.83703E-03 | 5.10296E-05 | 0 |
| 12 | -992.499 | -2.26937E-03 | 0 | 0 |
| 14 | -992.499 | 2.26937E-03 | 0 | 0 |
| 15 | -11.82 | 1.83703E-03 | -5.10296E-05 | 0 |
| 16 | -112.335 | 4.38857E-04 | -7.19917E-05 | 0 |
| 17 | -144.855 | 1.3012E-03 | 1.92446E-04 | 0 |
| 18 | -29.993 | -2.31315E-03 | 2.67174E-04 | -8.20378E-06 |
| 19 | -13.09 | -2.91976E-03 | 9.94891E-05 | -3.38774E-06 |
| 20 | -2.293 | 1.77915E-03 | 0 | 0 |
| 21 | -2.669 | 6.29227E-04 | 0 | 0 |
| 22 | -8.215 | -3.34614E-04 | 1.45043E-05 | 0 |
| 23 | 51.696 | 7.96667E-05 | 0 | 0 |
| 24 | 0.297 | -1.77235E-04 | 0 | 0 |
| 25 | -38.162 | -2.1664E-04 | 1.95771E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -66.52 | mm | 2 | printed | TABLE-US-00003 or the text next to it |
| m | magnification |  | -1 |  | 0.006 | printed | TABLE-US-00098, condition (5) |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens is symmetric and nearly afocal, so its focal length follows only roughly from radii with
  3 decimals: calculated -64.9 mm. The value `f` therefore has a wide tolerance.
- The patent prints the distance of the object, 10 mm, and a numerical aperture of 0.25 on both
  sides.

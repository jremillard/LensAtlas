# Microscope objective for a close object, 10 elements, 103.95 mm, magnification 1, NA 0.25

- lens: US9151937B2/table-1
- source: US9151937B2
- example: TABLE-US-00001 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.95
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements and 20 aspheric surfaces. The focal length is
103.95 mm, the magnification -1 and the numerical aperture on the side of the object 0.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.25.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.907 | 2.99 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -4.184 | 0.89 | air | asphere |
| 3 | 5.571 | 2.08 | 1.63490 / 23.88 | element 2, asphere |
| 4 | 2.582 | 1.78 | air | asphere |
| 5 | -12.567 | 1.55 | 1.53368 / 55.90 | element 3, asphere |
| 6 | -9.471 | 0.16 | air | asphere |
| 7 | -81.714 | 1.53 | 1.61417 / 25.64 | element 4, asphere |
| 8 | 16.993 | 1.27 | air | asphere |
| 9 | 10.146 | 0.89 | 1.53368 / 55.90 | element 5, asphere |
| 10 | 2551.254 | 0.05 | air | asphere |
| 11 | infinity | 0.05 | air | stop |
| 12 | -2551.254 | 0.89 | 1.53368 / 55.90 | element 6, asphere |
| 13 | -10.146 | 1.27 | air | asphere |
| 14 | -16.993 | 1.53 | 1.61417 / 25.64 | element 7, asphere |
| 15 | 81.714 | 0.16 | air | asphere |
| 16 | 9.471 | 1.55 | 1.53368 / 55.90 | element 8, asphere |
| 17 | 12.567 | 1.78 | air | asphere |
| 18 | -2.582 | 2.08 | 1.63490 / 23.88 | element 9, asphere |
| 19 | -5.571 | 0.89 | air | asphere |
| 20 | 4.184 | 2.99 | 1.53368 / 55.90 | element 10, asphere |
| 21 | -56.907 | 10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -971.414 | 5.02632E-04 | -1.89989E-05 | 7.41491E-08 |
| 2 | -3.546 | -1.17216E-04 | -3.40925E-06 | -7.1208E-08 |
| 3 | -0.82 | -3.68418E-04 | 1.23021E-06 | -1.91476E-07 |
| 4 | -2.549 | -5.11751E-05 | 2.59016E-05 | -4.23106E-06 |
| 5 | -41.834 | 1.16926E-03 | 4.04202E-05 | 5.90751E-07 |
| 6 | -10.826 | 1.20017E-03 | -1.67324E-04 | 1.00681E-05 |
| 7 | -323.372 | -1.33721E-03 | -7.57104E-05 | 0 |
| 8 | -56.057 | 5.62466E-04 | 2.318E-05 | 0 |
| 9 | -8.574 | -4.31572E-04 | 7.85879E-06 | 0 |
| 10 | -3367.122 | -1.08162E-03 | 0 | 0 |
| 12 | -3367.122 | 1.08162E-03 | 0 | 0 |
| 13 | -8.574 | 4.31572E-04 | -7.85879E-06 | 0 |
| 14 | -56.057 | -5.62466E-04 | -2.318E-05 | 0 |
| 15 | -323.372 | 1.33721E-03 | 7.57104E-05 | 0 |
| 16 | -10.826 | -1.20017E-03 | 1.67324E-04 | -1.00681E-05 |
| 17 | -41.834 | -1.16926E-03 | -4.04202E-05 | -5.90751E-07 |
| 18 | -2.549 | 5.11751E-05 | -2.59016E-05 | 4.23106E-06 |
| 19 | -0.82 | 3.68418E-04 | -1.23021E-06 | 1.91476E-07 |
| 20 | -3.546 | 1.17216E-04 | 3.40925E-06 | 7.1208E-08 |
| 21 | -971.414 | -5.02632E-04 | 1.89989E-05 | -7.41491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.95 | mm | 3.1 | printed | TABLE-US-00001 or the text next to it |
| m | magnification |  | -1 |  | 0.006 | printed | TABLE-US-00098, condition (5) |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens is symmetric and nearly afocal, so its focal length follows only roughly from radii with
  3 decimals: calculated 102.8 mm. The value `f` therefore has a wide tolerance.
- The patent prints the distance of the object, 10 mm, and a numerical aperture of 0.25 on both
  sides.

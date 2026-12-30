# Microscope objective for a close object, 10 elements, 117.54 mm, magnification 0.99, NA 0.25

- lens: US9151937B2/table-2
- source: US9151937B2
- example: TABLE-US-00002 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 117.54
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements and 20 aspheric surfaces. The focal length is
117.54 mm, the magnification -0.99 and the numerical aperture on the side of the object 0.25.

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
- Field: object heights up to 3.04.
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
| 12 | -2755.354 | 0.88 | 1.53368 / 55.90 | element 6, asphere |
| 13 | -10.197 | 1.27 | air | asphere |
| 14 | -17.162 | 1.52 | 1.61417 / 25.64 | element 7, asphere |
| 15 | 80.905 | 0.16 | air | asphere |
| 16 | 9.945 | 1.51 | 1.53368 / 55.90 | element 8, asphere |
| 17 | 13.196 | 1.78 | air | asphere |
| 18 | -2.579 | 2.1 | 1.63490 / 23.88 | element 9, asphere |
| 19 | -5.515 | 0.89 | air | asphere |
| 20 | 4.205 | 3.01 | 1.53368 / 55.90 | element 10, asphere |
| 21 | -52.429 | 9.95 | air | asphere, to the image |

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
| 12 | -1 | 1.0139E-03 | 0 | 0 |
| 13 | -34.706 | 1.53163E-04 | -3.32586E-05 | 0 |
| 14 | -115.47 | -3.35747E-04 | -6.40043E-05 | -2.43136E-06 |
| 15 | -3938.246 | 3.76944E-04 | 7.29277E-05 | -4.82792E-07 |
| 16 | -8.155 | -1.4539E-03 | 1.19689E-04 | -4.23958E-06 |
| 17 | -54.092 | -1.43817E-03 | -4.5651E-05 | -9.34587E-07 |
| 18 | -2.544 | -2.21738E-04 | -1.23369E-05 | 1.78875E-06 |
| 19 | -0.962 | 5.90516E-04 | -9.40093E-07 | 2.83619E-07 |
| 20 | -3.386 | -5.94157E-04 | -2.05054E-05 | -1.51161E-07 |
| 21 | -997.069 | -1.39558E-03 | 3.03292E-08 | -2.09782E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117.54 | mm | 3.5 | printed | TABLE-US-00002 or the text next to it |
| m | magnification |  | -0.99 |  | 0.006 | printed | TABLE-US-00098, condition (5) |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens is symmetric and nearly afocal, so its focal length follows only roughly from radii with
  3 decimals: calculated 117.9 mm. The value `f` therefore has a wide tolerance.
- The patent prints the distance of the object, 10 mm, and a numerical aperture of 0.25 on both
  sides.

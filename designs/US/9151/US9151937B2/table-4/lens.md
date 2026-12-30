# Microscope objective for a close object, 11 elements, 60.48 mm, magnification 1, NA 0.25

- lens: US9151937B2/table-4
- source: US9151937B2
- example: TABLE-US-00004 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 60.48
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements and 22 aspheric surfaces. The focal length is
60.48 mm, the magnification -1 and the numerical aperture on the side of the object 0.25.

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
| 1 | 118.590 | 3.22 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -4.253 | 1.22 | air | asphere |
| 3 | 5.650 | 2.03 | 1.63490 / 23.88 | element 2, asphere |
| 4 | 2.592 | 2.12 | air | asphere |
| 5 | -12.289 | 1.26 | 1.53368 / 55.90 | element 3, asphere |
| 6 | -10.692 | 0.42 | air | asphere |
| 7 | 2017.727 | 0.75 | 1.61417 / 25.64 | element 4, asphere |
| 8 | 18.173 | 0.91 | air | asphere |
| 9 | 9.307 | 1.21 | 1.53368 / 55.90 | element 5, asphere |
| 10 | -1637.972 | 0.05 | air | asphere |
| 11 | infinity | 0.05 | air | stop |
| 12 | 1637.972 | 1.21 | 1.53368 / 55.90 | element 6, asphere |
| 13 | -9.307 | 0.91 | air | asphere |
| 14 | -18.173 | 0.75 | 1.61417 / 25.64 | element 7, asphere |
| 15 | -2017.727 | 0.42 | air | asphere |
| 16 | 10.692 | 1.26 | 1.53368 / 55.90 | element 8, asphere |
| 17 | 12.289 | 2.12 | air | asphere |
| 18 | -2.552 | 1.28 | 1.63490 / 23.88 | element 9, asphere |
| 19 | -4.995 | 0.2 | air | asphere |
| 20 | -8.574 | 1.73 | 1.61417 / 25.64 | element 10, asphere |
| 21 | -10.336 | 0.27 | air | asphere |
| 22 | 4.253 | 3.22 | 1.53368 / 55.90 | element 11, asphere |
| 23 | -118.590 | 10 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -8136.47 | 5.71134E-04 | -2.00614E-05 | 0 |
| 2 | -3.272 | 9.59493E-05 | -1.26826E-05 | 0 |
| 3 | -1.068 | -5.23801E-04 | 0 | 0 |
| 4 | -2.482 | -8.7447E-04 | 0 | 0 |
| 5 | -40.369 | 1.4242E-04 | -3.86408E-05 | 7.11239E-06 |
| 6 | -10.478 | 1.17511E-03 | -2.78573E-04 | 1.44945E-05 |
| 7 | -29.482 | -1.47024E-03 | -9.2588E-05 | 0 |
| 8 | -73.068 | 2.28159E-04 | 2.12332E-05 | 0 |
| 9 | -8.721 | -3.04856E-04 | 1.03002E-05 | 0 |
| 10 | -9998.897 | -9.87805E-04 | 0 | 0 |
| 12 | -9998.897 | 9.87805E-04 | 0 | 0 |
| 13 | -8.721 | 3.04856E-04 | -1.03002E-05 | 0 |
| 14 | -73.068 | -2.28159E-04 | -2.12332E-05 | 0 |
| 15 | -29.482 | 1.47024E-03 | 9.2588E-05 | 0 |
| 16 | -10.478 | -1.17511E-03 | 2.78573E-04 | -1.44945E-05 |
| 17 | -40.369 | -1.4242E-04 | 3.86408E-05 | -7.11239E-06 |
| 18 | -2.482 | 8.47704E-04 | -1.73683E-05 | 0 |
| 19 | -1.007 | 1.6179E-03 | -3.90652E-05 | 0 |
| 20 | -5.877 | 7.79125E-04 | -1.32507E-05 | 0 |
| 21 | -1.068 | 5.7993E-04 | 8.86427E-07 | 0 |
| 22 | -3.272 | -9.59493E-05 | 1.26826E-05 | 0 |
| 23 | -8136.47 | -5.71134E-04 | 2.00614E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.48 | mm | 1.8 | printed | TABLE-US-00004 or the text next to it |
| m | magnification |  | -1 |  | 0.006 | printed | TABLE-US-00098, condition (5) |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens is symmetric and nearly afocal, so its focal length follows only roughly from radii with
  3 decimals: calculated 59.2 mm. The value `f` therefore has a wide tolerance.
- The patent prints the distance of the object, 10 mm, and a numerical aperture of 0.25 on both
  sides.

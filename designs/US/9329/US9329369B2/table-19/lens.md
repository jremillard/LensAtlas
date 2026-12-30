# Microscope objective for a close object, 13 elements, 9.09 mm, magnification 1, NA 0.15

- lens: US9329369B2/table-19
- source: US9329369B2
- example: TABLE-US-00019 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.09
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 9.09 mm, the magnification -1
and the numerical aperture on the side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written the way of the patent: as a layer without thickness and with the
  index 1001.00000 and the Abbe number -3.45 (Sweatt model). The small difference of the two radii
  gives its power.

## System

- Object at a distance of 27.8742 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.15.
- Field: object heights up to 4.92.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.792 | 2.15 | 1.60999 / 27.48 | element 1 |
| 2 | 23.978 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 3 | 23.978 | 0.2 | 1.63762 / 34.21 | element 2 |
| 4 | 23.780 | 2.78 | air |  |
| 5 | 14.045 | 4.5 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -93.714 | 0.1 | air |  |
| 7 | 12.954 | 2.81 | 1.49700 / 81.61 | element 4 |
| 8 | 48.862 | 0.93 | air | asphere |
| 9 | 27.146 | 2.74 | 1.61800 / 63.33 | element 5 |
| 10 | -13.584 | 0.73 | 1.72047 / 34.71 | element 6 |
| 11 | 18.090 | 1.34 | air |  |
| 12 | infinity | 0.02 | air | stop |
| 13 | 13.257 | 0.72 | 1.90366 / 31.32 | element 7 |
| 14 | 5.010 | 1.34 | 1.61800 / 63.33 | element 8 |
| 15 | 8.118 | 0.75 | air |  |
| 16 | 6.148 | 2.11 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 10.525 | 2.08 | air | asphere |
| 18 | -7.323 | 3.11 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -7.585 | 0.91 | air | asphere |
| 20 | 14.481 | 3.56 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -16.233 | 1.9 | air | asphere |
| 22 | -12.939 | 0.71 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 41.071 | 4.34 | air | asphere |
| 24 | -7.245 | 0.7 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 54812.275 | 1.21 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -0.985 | -4.5814E-06 | 0 |
| 8 | 0 | 3.12616E-05 | 0 |
| 16 | -0.579 | -1.17288E-04 | 0 |
| 17 | 0 | -4.12749E-05 | 0 |
| 18 | 0 | -8.96232E-05 | 0 |
| 19 | 0 | 5.26452E-05 | 0 |
| 20 | 0 | 3.84196E-05 | 0 |
| 21 | 0 | 6.16533E-05 | 0 |
| 22 | 0 | 1.473E-04 | 0 |
| 23 | 0 | -6.49627E-05 | 0 |
| 24 | 0 | -5.07397E-05 | 0 |
| 25 | 0 | -5.85345E-04 | 1.30476E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.09 | mm | 0.0364 | printed | TABLE-US-00019 or the text next to it |
| m | magnification |  | -1 |  | 0.011 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 5.97, 1.89 and 0.37 micrometers.
- The two radii of the diffractive layer are the same as printed, because the patent rounds them to
  three decimals. So its small power is lost in the table. The focal length is 9.09 as printed and
  9.081 calculated.

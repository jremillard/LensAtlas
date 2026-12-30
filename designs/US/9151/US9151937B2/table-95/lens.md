# Microscope objective for a close object, 13 elements, 3.75 mm, magnification 2, NA 0.32

- lens: US9151937B2/table-95
- source: US9151937B2
- example: TABLE-US-00095 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.75
- numerical_aperture: 0.32
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 3.75 mm, the magnification -2
and the numerical aperture on the side of the object 0.32.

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

- Object at a distance of 2.1081 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.32.
- Field: object heights up to 1.935.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.000 | 2.11 | 1.53368 / 55.90 | element 1 |
| 2 | -5.323 | 0.1 | air | asphere |
| 3 | 22.215 | 2.37 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -9.110 | 2.81 | air |  |
| 5 | -5.145 | 0.5 | 1.60999 / 27.48 | element 3 |
| 6 | -11.263 | 0 | 1001.00000 / -3.45 | diffractive layer |
| 7 | -11.263 | 0.2 | 1.63762 / 34.21 | element 4 |
| 8 | 91.067 | 0.65 | air |  |
| 9 | 83.446 | 2.36 | 1.61800 / 63.33 | element 5 |
| 10 | -4.282 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | -10.570 | 0.1 | air |  |
| 12 | infinity | 1.06 | air | stop |
| 13 | -11.698 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 10.934 | 2.92 | 1.61800 / 63.33 | element 8 |
| 15 | -10.364 | 0.05 | air |  |
| 16 | 10.909 | 3.56 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -11.347 | 2.54 | air | asphere |
| 18 | 10.087 | 1.66 | 1.58364 / 30.30 | element 10, asphere |
| 19 | 7.386 | 4.73 | air | asphere |
| 20 | 13.468 | 2.76 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -20.719 | 2.7 | air |  |
| 22 | 127.874 | 0.5 | 1.53368 / 55.90 | element 12 |
| 23 | 4.905 | 2.69 | air |  |
| 24 | -6.683 | 0.5 | 1.53368 / 55.90 | element 13 |
| 25 | 42.216 | 1.1 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 4.4501E-05 | 0 |
| 3 | 0 | 8.14332E-05 | 0 |
| 16 | 0 | -2.69612E-04 | 0 |
| 17 | 0 | 9.67105E-05 | 0 |
| 18 | 0 | -2.8128E-05 | 0 |
| 19 | 0 | 4.63309E-05 | 0 |
| 20 | 0 | -7.88627E-05 | 0 |
| 25 | 0 | -1.52626E-03 | -3.11735E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.0304 | printed | TABLE-US-00095 or the text next to it |
| m | magnification |  | -2 |  | 0.016 | printed | TABLE-US-00095 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 0.3, 0.71 and 0.22 micrometers.
- The two radii of the diffractive layer are the same as printed, because the patent rounds them to
  three decimals. So its small power is lost in the table. The focal length is 3.75 as printed and
  3.774 calculated.

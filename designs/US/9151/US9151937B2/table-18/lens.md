# Microscope objective for a close object, 10 elements, 8.63 mm, magnification 1.04, NA 0.15

- lens: US9151937B2/table-18
- source: US9151937B2
- example: TABLE-US-00018 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.63
- numerical_aperture: 0.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 8.63 mm, the magnification
-1.04 and the numerical aperture on the side of the object 0.15.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.0074 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.15.
- Field: object heights up to 4.7308.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.000 | 3.41 | 1.49700 / 81.61 | element 1 |
| 2 | -21.403 | 0.1 | air |  |
| 3 | 10.837 | 2.84 | 1.49700 / 81.61 | element 2 |
| 4 | 419.463 | 0.1 | air | asphere |
| 5 | 29.618 | 2.52 | 1.61800 / 63.33 | element 3 |
| 6 | -14.040 | 0.7 | 1.72047 / 34.71 | element 4 |
| 7 | 9.509 | 3.36 | air |  |
| 8 | infinity | 0.2 | air | stop |
| 9 | 15.000 | 0.7 | 1.59551 / 39.24 | element 5 |
| 10 | 4.665 | 2.31 | 1.64769 / 33.79 | element 6 |
| 11 | 14.569 | 0.75 | air |  |
| 12 | 18.814 | 2.92 | 1.49700 / 81.61 | element 7, asphere |
| 13 | -8.306 | 0.1 | air | asphere |
| 14 | -27.184 | 4.5 | 1.86400 / 40.58 | element 8 |
| 15 | -13.984 | 0.8 | air |  |
| 16 | -10.364 | 2.42 | 1.56384 / 60.67 | element 9 |
| 17 | 42.568 | 2.09 | air |  |
| 18 | -4.588 | 0.88 | 1.53368 / 55.90 | element 10, asphere |
| 19 | -17.205 | 3.7 | air | asphere |
| 20 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 21 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.96955E-04 | 0 |
| 12 | -0.579 | 1.16008E-04 | 0 |
| 13 | 0 | 6.10145E-04 | 0 |
| 18 | 0 | 5.15864E-04 | 0 |
| 19 | 0 | -8.95475E-04 | -1.08381E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.63 | mm | 0.0345 | printed | TABLE-US-00018 or the text next to it |
| m | magnification |  | -1.04 |  | 0.0042 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.42, 2.04 and 0.7 micrometers.

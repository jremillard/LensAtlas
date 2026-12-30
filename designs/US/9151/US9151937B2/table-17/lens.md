# Microscope objective for a close object, 9 elements, 10.21 mm, magnification 1.05, NA 0.2

- lens: US9151937B2/table-17
- source: US9151937B2
- example: TABLE-US-00017 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.21
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 9 elements. The focal length is 10.21 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.7815 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.2.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.001 | 3.55 | 1.49700 / 81.61 | element 1 |
| 2 | -20.144 | 0.1 | air |  |
| 3 | 14.839 | 2.95 | 1.49700 / 81.61 | element 2 |
| 4 | -204.753 | 1.38 | air | asphere |
| 5 | 9.541 | 3.61 | 1.61800 / 63.33 | element 3 |
| 6 | -22.503 | 0.94 | 1.72047 / 34.71 | element 4 |
| 7 | 5.977 | 1.25 | air |  |
| 8 | infinity | 1.09 | air | stop |
| 9 | -7.570 | 1.76 | 1.90366 / 31.32 | element 5 |
| 10 | -16.099 | 2.78 | 1.61800 / 63.33 | element 6 |
| 11 | -10.217 | 0.1 | air |  |
| 12 | 11.695 | 5.99 | 1.49700 / 81.61 | element 7, asphere |
| 13 | -15.540 | 1.31 | air | asphere |
| 14 | 26.431 | 2.57 | 1.58364 / 30.30 | element 8, asphere |
| 15 | 405.879 | 5.84 | air | asphere |
| 16 | -6.493 | 0.7 | 1.53368 / 55.90 | element 9, asphere |
| 17 | 676.071 | 3.7 | air | asphere |
| 18 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 19 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 5.71106E-05 | 0 |
| 12 | -0.579 | 1.53768E-05 | 0 |
| 13 | 0 | 6.02131E-05 | 0 |
| 14 | 0 | -8.63826E-05 | 0 |
| 15 | 0 | -5.74333E-05 | 0 |
| 16 | 0 | 1.82606E-04 | 0 |
| 17 | 0 | -4.51042E-04 | -1.53697E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.21 | mm | 0.0408 | printed | TABLE-US-00017 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 3.27, 1.15 and 0.23 micrometers.

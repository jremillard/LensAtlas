# Microscope objective for a close object, 11 elements, 8.59 mm, magnification 1.05, NA 0.13

- lens: US9151937B2/table-13
- source: US9151937B2
- example: TABLE-US-00013 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.59
- numerical_aperture: 0.13
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 8.59 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.13.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.0275 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.13.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.665 | 2.51 | 1.84666 / 23.77 | element 1 |
| 2 | -21.643 | 0.3 | air | conic |
| 3 | -78.703 | 0.5 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 8.889 | 0.3 | air | asphere |
| 5 | 8.817 | 3.03 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -86.120 | 0.1 | air |  |
| 7 | 9.186 | 3.18 | 1.49700 / 81.61 | element 4 |
| 8 | -23.055 | 0.3 | air |  |
| 9 | 12.987 | 2.57 | 1.61800 / 63.33 | element 5 |
| 10 | -22.422 | 0.87 | 1.72047 / 34.71 | element 6 |
| 11 | 5.211 | 0.94 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 19.357 | 1.64 | 1.61800 / 63.33 | element 7 |
| 14 | -39.123 | 0.5 | 1.72047 / 34.71 | element 8 |
| 15 | 11.556 | 3.6 | air |  |
| 16 | 11.244 | 2.21 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 5498.309 | 2.42 | air | asphere |
| 18 | 8.310 | 2.64 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 32.497 | 2.45 | air | asphere |
| 20 | -8.166 | 0.75 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 18.771 | 2.2 | air | asphere |
| 22 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -3.077 | 0 |
| 3 | 0 | -3.60571E-05 |
| 4 | 0 | -1.12816E-04 |
| 5 | -0.996 | -7.73645E-05 |
| 16 | -0.579 | 7.09702E-04 |
| 17 | 0 | 5.12138E-04 |
| 18 | -0.174 | -2.01937E-06 |
| 19 | 0 | -3.03025E-07 |
| 20 | 0 | 1.53947E-06 |
| 21 | 0 | -1.55823E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.59 | mm | 0.0344 | printed | TABLE-US-00013 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.54, 0.22 and 0.02 micrometers.

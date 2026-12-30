# Microscope objective for a close object, 12 elements, 7.74 mm, magnification 1.33, NA 0.2

- lens: US9151937B2/table-48
- source: US9151937B2
- example: TABLE-US-00048 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.74
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.74 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.9966 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39350.564 | 2.8 | 1.84666 / 23.77 | element 1 |
| 2 | -15.096 | 0.36 | air | conic |
| 3 | -15.047 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 15.659 | 0.3 | air | asphere |
| 5 | 14.778 | 3.69 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -22.190 | 0.1 | air |  |
| 7 | 19.531 | 4.09 | 1.49700 / 81.61 | element 4 |
| 8 | -14.652 | 0.3 | air | asphere |
| 9 | 17.123 | 2.28 | 1.61800 / 63.33 | element 5 |
| 10 | 199.434 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 10.381 | 4.19 | air |  |
| 12 | infinity | 4.31 | air | stop |
| 13 | -76.959 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 8.399 | 2.01 | 1.61800 / 63.33 | element 8 |
| 15 | 22.390 | 3.54 | air |  |
| 16 | 14.258 | 3.78 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -14.525 | 2.72 | air | asphere |
| 18 | 14.720 | 2.59 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 53.371 | 4.84 | air | asphere |
| 20 | -13.285 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 25.319 | 1.55 | air | asphere |
| 22 | -14.684 | 0.89 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 31.963 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.684 | 0 |
| 3 | 0 | -8.51383E-05 |
| 4 | 0 | -1.17461E-04 |
| 5 | -0.882 | -1.4947E-04 |
| 8 | -0.931 | 1.39588E-05 |
| 16 | -0.579 | -3.93181E-05 |
| 17 | 0 | 3.7398E-05 |
| 18 | 0.481 | 9.25556E-07 |
| 19 | 0 | -2.64171E-06 |
| 20 | 0 | 4.07916E-06 |
| 21 | 0 | -5.4725E-06 |
| 22 | 0 | 4.1659E-06 |
| 23 | 0 | -6.37036E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.74 | mm | 0.031 | printed | TABLE-US-00048 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00048 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.4, 0.45 and 0.21 micrometers.

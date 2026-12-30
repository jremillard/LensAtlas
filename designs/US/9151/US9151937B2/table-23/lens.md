# Microscope objective for a close object, 14 elements, 8.95 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-23
- source: US9151937B2
- example: TABLE-US-00023 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.95
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements. The focal length is 8.95 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.0197 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.347 | 0.7 | 1.83400 / 37.16 | element 1 |
| 2 | 19.857 | 2.68 | 1.84666 / 23.77 | element 2 |
| 3 | 82.525 | 0.1 | air |  |
| 4 | 28.223 | 0.7 | 1.65412 / 39.68 | element 3 |
| 5 | 13.598 | 0.1 | air |  |
| 6 | 13.218 | 4.13 | 1.49700 / 81.61 | element 4, asphere |
| 7 | -426.276 | 0.1 | air |  |
| 8 | 12.661 | 3.24 | 1.49700 / 81.61 | element 5 |
| 9 | -620.123 | 0.1 | air | asphere |
| 10 | 23.276 | 3.03 | 1.61800 / 63.33 | element 6 |
| 11 | -15.973 | 0.7 | 1.72047 / 34.71 | element 7 |
| 12 | 14.351 | 0.94 | air |  |
| 13 | infinity | -0.12 | air | stop |
| 14 | 52.229 | 0.7 | 1.90366 / 31.32 | element 8 |
| 15 | 6.517 | 2.05 | 1.61800 / 63.33 | element 9 |
| 16 | 14.011 | 0.1 | air |  |
| 17 | 7.279 | 3.7 | 1.49700 / 81.61 | element 10, asphere |
| 18 | -52.147 | 6.22 | air | asphere |
| 19 | -8.485 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 20 | 18.496 | 2.19 | air | asphere |
| 21 | 16.238 | 3.38 | 1.58364 / 30.30 | element 12, asphere |
| 22 | -8.208 | 3.48 | air | asphere |
| 23 | -14.030 | 0.8 | 1.49700 / 81.61 | element 13, asphere |
| 24 | 10.694 | 2.34 | air | asphere |
| 25 | -13.561 | 0.7 | 1.53368 / 55.90 | element 14, asphere |
| 26 | -32.525 | 1.56 | air | asphere |
| 27 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 28 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0.102 | -3.11348E-06 | 0 |
| 9 | 0 | 7.09963E-05 | 0 |
| 17 | -0.579 | -1.62833E-04 | 0 |
| 18 | 0 | -2.59299E-04 | 0 |
| 19 | 0 | 2.69659E-05 | 0 |
| 20 | 0 | 5.59803E-04 | 0 |
| 21 | 0 | -2.63419E-04 | 0 |
| 22 | 0 | 1.85257E-04 | 0 |
| 23 | 0 | 1.30466E-10 | 0 |
| 24 | 0 | -4.02512E-11 | 0 |
| 25 | 0 | 1.98197E-11 | 0 |
| 26 | 0 | -7.91121E-04 | -7.745E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.95 | mm | 0.0358 | printed | TABLE-US-00023 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 0.18, 1.3 and 0.68 micrometers.

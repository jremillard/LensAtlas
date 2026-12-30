# Microscope objective for a close object, 12 elements, 15.97 mm, magnification 1.4, NA 0.17

- lens: US9151937B2/table-53
- source: US9151937B2
- example: TABLE-US-00053 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.97
- numerical_aperture: 0.17
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 15.97 mm, the magnification
-1.4 and the numerical aperture on the side of the object 0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.0672 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.17.
- Field: object heights up to 3.5143.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.275 | 2.7 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -30.659 | 2.3 | air | asphere |
| 3 | -17.537 | 2.26 | 1.65412 / 39.68 | element 2 |
| 4 | 35.866 | 0.35 | air |  |
| 5 | 27.673 | 3.95 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -17.104 | 0.1 | air |  |
| 7 | 9.747 | 3.94 | 1.49700 / 81.61 | element 4 |
| 8 | 162.593 | 0.1 | air | asphere |
| 9 | 24.099 | 3.09 | 1.61800 / 63.33 | element 5 |
| 10 | -26.964 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 12.683 | 0.88 | air |  |
| 12 | infinity | 0.07 | air | stop |
| 13 | 64.816 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 7.829 | 1.84 | 1.61800 / 63.33 | element 8 |
| 15 | 10.768 | 0.1 | air |  |
| 16 | 6.611 | 3.23 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -21.476 | 1.33 | air | asphere |
| 18 | -267.827 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 6.489 | 6.45 | air | asphere |
| 20 | 23.224 | 3.31 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -9.742 | 3.29 | air | asphere |
| 22 | -7.668 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 185.012 | 13.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.37043E-05 | 0 |
| 2 | 0 | 8.05222E-05 | 0 |
| 5 | 0.415 | 9.29789E-06 | 0 |
| 8 | 0 | 1.46231E-04 | 0 |
| 16 | -0.579 | -1.60507E-04 | 0 |
| 17 | 0 | 1.24501E-04 | 0 |
| 18 | 0 | -1.08756E-04 | 0 |
| 19 | 0 | -6.99654E-04 | 0 |
| 20 | 0 | -3.08028E-04 | 0 |
| 21 | 0 | -1.14935E-04 | 0 |
| 22 | 0 | -6.5385E-04 | 0 |
| 23 | 0 | -9.34773E-04 | 6.44915E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.97 | mm | 0.0639 | printed | TABLE-US-00053 or the text next to it |
| m | magnification |  | -1.4 |  | 0.0056 | printed | TABLE-US-00053 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 1.3, 0.03 and 0.36 micrometers.

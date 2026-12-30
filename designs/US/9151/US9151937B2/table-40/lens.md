# Microscope objective for a close object, 11 elements, 11.19 mm, magnification 1.3, NA 0.23

- lens: US9151937B2/table-40
- source: US9151937B2
- example: TABLE-US-00040 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.19
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 11.19 mm, the magnification
-1.3 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.5894 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.7846.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.980 | 5.56 | 1.49700 / 81.61 | element 1, asphere |
| 2 | -20.000 | 0.9 | 1.51633 / 64.06 | element 2, asphere |
| 3 | 13.407 | 1.32 | air | asphere |
| 4 | 13.448 | 4.59 | 1.49700 / 81.61 | element 3, asphere |
| 5 | -23.931 | 0.1 | air |  |
| 6 | 20.404 | 3.02 | 1.49700 / 81.61 | element 4 |
| 7 | -54.118 | 0.3 | air | asphere |
| 8 | 15.790 | 4.48 | 1.61800 / 63.33 | element 5 |
| 9 | -19.586 | 0.7 | 1.72047 / 34.71 | element 6 |
| 10 | 16.357 | 0.91 | air |  |
| 11 | infinity | 0.94 | air | stop |
| 12 | 14.986 | 4.5 | 1.75500 / 52.32 | element 7 |
| 13 | -30.000 | 1.15 | 1.62588 / 35.70 | element 8 |
| 14 | 5.558 | 3.03 | air |  |
| 15 | -7.759 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 16 | -9.446 | 0.3 | air | asphere |
| 17 | 14.699 | 4.5 | 1.80610 / 40.40 | element 10, asphere |
| 18 | -33.410 | 2.7 | air | asphere |
| 19 | -12.364 | 2.02 | 1.53368 / 55.90 | element 11, asphere |
| 20 | 20.278 | 1.43 | air | asphere |
| 21 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 22 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.72147E-06 | -1.56655E-07 |
| 2 | 0 | 4.95212E-06 | 0 |
| 3 | 0 | 7.5199E-06 | 0 |
| 4 | -0.28 | -4.12102E-05 | 0 |
| 7 | 0 | 9.26104E-05 | 0 |
| 15 | -0.579 | -1.80982E-05 | 0 |
| 16 | 0 | 6.97386E-05 | 0 |
| 17 | 0 | -8.07041E-05 | 0 |
| 18 | 0 | -1.42087E-04 | 0 |
| 19 | 0 | 1.27864E-04 | 0 |
| 20 | 0 | -1.23475E-04 | -7.64122E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.19 | mm | 0.0448 | printed | TABLE-US-00040 or the text next to it |
| m | magnification |  | -1.3 |  | 0.0052 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table does not give the distance of the object. It is calculated from the printed distance of
  the image, and the printed magnification follows from it. Rays from the middle of the object at 100,
  70 and 40 percent of the aperture miss the image point by 2.32, 0.88 and 0.29 micrometers.

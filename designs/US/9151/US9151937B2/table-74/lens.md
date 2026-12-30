# Microscope objective for a close object, 14 elements, 23.92 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-74
- source: US9151937B2
- example: TABLE-US-00074 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.92
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements. The focal length is 23.92 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.5248 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 16.2632.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.220 | 11.55 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -110.607 | 0.8 | air | asphere |
| 3 | 69.374 | 9.96 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -55.648 | 11.12 | air | asphere |
| 5 | -53.462 | 3.04 | 1.58364 / 30.30 | element 3, asphere |
| 6 | -1333.696 | 0.3 | air | asphere |
| 7 | 41.975 | 11.11 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -33.586 | 6.66 | air | asphere |
| 9 | -93.239 | 5.38 | 1.61800 / 63.33 | element 5 |
| 10 | -21.843 | 1 | 1.72047 / 34.71 | element 6 |
| 11 | 39.981 | 13.59 | air |  |
| 12 | infinity | 1.53 | air | stop |
| 13 | -61.889 | 1 | 1.72047 / 34.71 | element 7 |
| 14 | 50.762 | 5.24 | 1.61800 / 63.33 | element 8 |
| 15 | -54.934 | 0.1 | air |  |
| 16 | 59.467 | 7.14 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -66.460 | 0.1 | air | asphere |
| 18 | 82.096 | 7.55 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -54.564 | 3.09 | air | asphere |
| 20 | -64.204 | 3 | 1.58364 / 30.30 | element 11, asphere |
| 21 | 444.592 | 8.67 | air | asphere |
| 22 | 71.214 | 10.98 | 1.63490 / 23.88 | element 12, asphere |
| 23 | -83.225 | 28.34 | air | asphere |
| 24 | -67.867 | 6.01 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -608.925 | 5.07 | air | asphere |
| 26 | -29.940 | 1 | 1.53368 / 55.90 | element 14, asphere |
| 27 | 92.925 | 5 | air | asphere |
| 28 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 29 | infinity | 6.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.559 | 7.43178E-07 | 9.21714E-09 | 5.34633E-12 | 0 |
| 2 | -56.705 | 1.26171E-05 | -2.11058E-08 | 1.11767E-11 | 0 |
| 3 | -0.891 | -4.74513E-07 | -1.03632E-10 | 4.27759E-13 | 0 |
| 4 | -2.005 | -2.95949E-07 | 1.71592E-09 | -1.02814E-12 | 0 |
| 5 | 0 | 1.12076E-06 | -3.15698E-09 | -9.10021E-12 | 0 |
| 6 | 0 | -1.68052E-06 | -2.21792E-10 | -7.11388E-12 | 0 |
| 7 | -2.402 | -2.97163E-07 | -2.14703E-09 | 5.48901E-12 | 0 |
| 8 | -3.764 | -7.20305E-07 | -1.04316E-09 | 3.58089E-12 | 0 |
| 16 | -0.278 | 9.99889E-07 | -1.23318E-09 | -5.2602E-13 | 0 |
| 17 | -0.949 | 6.09329E-08 | -2.45917E-10 | 8.84736E-16 | 0 |
| 18 | 3.43 | 2.90794E-08 | 5.65189E-10 | -6.3963E-16 | 0 |
| 19 | -2.16 | -3.62571E-07 | -3.42492E-09 | -3.01979E-13 | 0 |
| 20 | -0.38 | 9.15647E-07 | -7.3047E-09 | -7.03078E-13 | 0 |
| 21 | 0 | 1.54086E-06 | 1.31932E-09 | 6.29723E-16 | 0 |
| 22 | -8.393 | 1.48279E-07 | 1.47956E-10 | 2.41697E-13 | -4.40436E-16 |
| 23 | 0 | -1.31114E-06 | 1.09844E-09 | -5.20796E-13 | 1.481E-16 |
| 24 | -2.311 | -2.41567E-05 | 2.27044E-08 | -4.28423E-11 | -3.47983E-14 |
| 25 | 0 | -4.10895E-06 | -3.67106E-09 | -4.04819E-11 | -2.16188E-17 |
| 26 | 0 | -1.11631E-06 | 8.03468E-09 | -1.0876E-11 | 2.40056E-17 |
| 27 | -33.623 | -2.66905E-05 | 4.78713E-08 | -7.55486E-11 | 4.72095E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.92 | mm | 0.0957 | printed | TABLE-US-00074 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00074 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -54.58 | mm | 0.327 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 37.85 | mm | 0.227 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -95.51 | mm | 0.573 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 39.47 | mm | 0.237 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 44.87 | mm | 0.269 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -19.47 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -38.56 | mm | 0.231 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 43.51 | mm | 0.261 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 64.36 | mm | 0.386 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 67.19 | mm | 0.403 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -95.92 | mm | 0.576 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 62.16 | mm | 0.373 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -143.67 | mm | 0.862 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -42.31 | mm | 0.254 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.51, 0.28 and 0.57
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 11.55 mm, object height
  16.3 mm, diameter of the stop 25.14 mm, greatest angle of a central ray at the image 24.74
  degrees. This file gives 11.52, 16.26, 23.84 (filled by the rays at the printed numerical
  aperture) and 24.7.

# Microscope objective for a close object, 13 elements, 8.65 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-75
- source: US9151937B2
- example: TABLE-US-00075 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.65
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 8.65 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.1514 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.23.
- Field: object heights up to 8.1353.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.167 | 3.69 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -6801.076 | 0.08 | air | asphere |
| 3 | 21.678 | 6.12 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -284.362 | 0.36 | air | asphere |
| 5 | 12.760 | 5.89 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -83.302 | 2.65 | air | asphere |
| 7 | -13.598 | 1.64 | 1.59522 / 67.74 | element 4 |
| 8 | -8.480 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 110.487 | 4.96 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | -48.292 | 0.7 | 1.72047 / 34.71 | element 6 |
| 12 | 19.168 | 3.57 | 1.61800 / 63.33 | element 7 |
| 13 | -22.873 | 0.05 | air |  |
| 14 | 28.235 | 4.2 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -20.667 | 0.05 | air | asphere |
| 16 | 30.523 | 4.86 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -26.992 | 2.22 | air | asphere |
| 18 | -43.570 | 1.92 | 1.58364 / 30.30 | element 10, asphere |
| 19 | 28.439 | 3.33 | air | asphere |
| 20 | 37.236 | 3.81 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -37.308 | 12.91 | air | asphere |
| 22 | -11.417 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | -54.620 | 3.52 | air | asphere |
| 24 | -15.141 | 1 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 52.853 | 1.42 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -4.386 | 8.13964E-05 | 0 |
| 2 | -48.345 | -1.43933E-04 | -8E-08 |
| 3 | -0.148 | 2.62435E-05 | 7.46587E-08 |
| 4 | -2.471 | 1.13156E-04 | -3.03432E-07 |
| 5 | 0 | -3.28501E-05 | 0 |
| 6 | 0 | 1.86975E-04 | 1.18474E-06 |
| 14 | -0.451 | -7.69062E-06 | -1.43734E-08 |
| 15 | -1.249 | 2.02493E-05 | 4.19132E-09 |
| 16 | 0 | -8.45589E-06 | 8.20795E-08 |
| 17 | -1.911 | -3.58629E-05 | 5.27389E-08 |
| 18 | -0.212 | -6.84952E-05 | -5.77815E-08 |
| 19 | 0 | -4.80004E-05 | -6.13427E-08 |
| 20 | -6.911 | 3.04669E-05 | -1.68754E-07 |
| 21 | 0 | 1.99883E-06 | -1.14266E-08 |
| 22 | 0 | -3.55672E-05 | 1.28738E-06 |
| 23 | 0 | 7.7168E-05 | 0 |
| 24 | 0 | 1.41483E-04 | 1E-07 |
| 25 | -200 | -1.00622E-04 | -2.3297E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.65 | mm | 0.0346 | printed | TABLE-US-00075 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00075 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -34.14 | mm | 0.205 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 24.01 | mm | 0.144 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 22.73 | mm | 0.136 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 33.81 | mm | 0.203 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -10.9 | mm | 0.0654 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -18.96 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 17.44 | mm | 0.105 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 24.71 | mm | 0.148 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 29.65 | mm | 0.178 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -29.2 | mm | 0.175 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 29.95 | mm | 0.18 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -27.2 | mm | 0.163 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -21.94 | mm | 0.132 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.73, 1.71 and 0.32
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 6.14 mm, object height 8.1
  mm, diameter of the stop 10.01 mm, greatest angle of a central ray at the image 24.88 degrees.
  This file gives 6.15, 8.14, 10.05 (filled by the rays at the printed numerical aperture) and 24.2.

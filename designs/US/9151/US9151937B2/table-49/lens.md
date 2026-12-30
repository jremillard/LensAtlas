# Microscope objective for a close object, 12 elements, 7.45 mm, magnification 1.33, NA 0.2

- lens: US9151937B2/table-49
- source: US9151937B2
- example: TABLE-US-00049 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.45
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.45 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.0403 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -759.356 | 2.69 | 1.84666 / 23.77 | element 1 |
| 2 | -16.189 | 0.67 | air | conic |
| 3 | -15.594 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.189 | 0.3 | air | asphere |
| 5 | 12.715 | 3.6 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -30.208 | 0.1 | air |  |
| 7 | 18.195 | 4.42 | 1.49700 / 81.61 | element 4 |
| 8 | -14.458 | 0.3 | air | asphere |
| 9 | 23.874 | 1.96 | 1.61800 / 63.33 | element 5 |
| 10 | 58.560 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 13.172 | 5.42 | air |  |
| 12 | infinity | 5.58 | air | stop |
| 13 | 224.670 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 9.058 | 2.04 | 1.61800 / 63.33 | element 8 |
| 15 | 19.643 | 0.9 | air |  |
| 16 | 9.888 | 3.32 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -27.891 | 2.58 | air | asphere |
| 18 | 9.778 | 2.4 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 18.665 | 4.6 | air | asphere |
| 20 | -8.157 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 2626.112 | 1.31 | air | asphere |
| 22 | -9.615 | 2.09 | 1.53368 / 55.90 | element 12, asphere |
| 23 | -515.428 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.608 | 0 |
| 3 | 0 | -9.35581E-05 |
| 4 | 0 | -1.70494E-04 |
| 5 | -1.128 | -1.69703E-04 |
| 8 | -1.027 | 9.58875E-06 |
| 16 | -0.579 | 8.05044E-05 |
| 17 | 0 | 9.03489E-05 |
| 18 | -0.016 | 3.31417E-06 |
| 19 | 0 | -2.16071E-06 |
| 20 | 0 | 2.33119E-06 |
| 21 | 0 | -5.11799E-06 |
| 22 | 0 | 2.87005E-06 |
| 23 | 0 | -7.50459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.45 | mm | 0.0298 | printed | TABLE-US-00049 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00049 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.51 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -12.13 | mm | 0.0728 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 18.52 | mm | 0.111 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.97 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 63.84 | mm | 0.383 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -23.74 | mm | 0.142 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -13.12 | mm | 0.0787 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 25.33 | mm | 0.152 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 15.13 | mm | 0.0908 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 29.27 | mm | 0.176 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -15.24 | mm | 0.0914 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -18.39 | mm | 0.11 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.9, 0.06 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.02 mm, object height
  3.7 mm, diameter of the stop 6.58 mm, greatest angle of a central ray at the image 24.96 degrees.
  This file gives 16.04, 3.70, 6.59 (filled by the rays at the printed numerical aperture) and 25.1.

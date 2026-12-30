# Microscope objective for a close object, 11 elements, 5.52 mm, magnification 1.55, NA 0.31

- lens: US9151937B2/table-30
- source: US9151937B2
- example: TABLE-US-00030 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.52
- numerical_aperture: 0.31
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements and 12 aspheric surfaces. The focal length is 5.52
mm, the magnification -1.55 and the numerical aperture on the side of the object 0.31.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.1781 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.31.
- Field: object heights up to 3.1742.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.930 | 3.24 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 61.126 | 0.64 | air | asphere |
| 3 | 20.022 | 2.36 | 1.49700 / 81.61 | element 2, asphere |
| 4 | 64.679 | 0.1 | air |  |
| 5 | 14.877 | 3.79 | 1.49700 / 81.61 | element 3 |
| 6 | -20.728 | 0.44 | air | asphere |
| 7 | -22.514 | 2.78 | 1.61800 / 63.33 | element 4 |
| 8 | -8.591 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | -28.840 | 0.09 | air |  |
| 10 | infinity | 0.69 | air | stop |
| 11 | -75.968 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 10.025 | 3.17 | 1.61800 / 63.33 | element 7 |
| 13 | -47.134 | 7.43 | air |  |
| 14 | 11.048 | 4.18 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 29.122 | 8.18 | air | asphere |
| 16 | 16.083 | 3.74 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -23.253 | 3 | air | asphere |
| 18 | -11.275 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 22.496 | 2.4 | air | asphere |
| 20 | -8.030 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 19.993 | 1.2 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 5.96209E-05 | 0 |
| 2 | 0 | 4.52358E-05 | 0 |
| 3 | 3.494 | -1.04703E-04 | 0 |
| 6 | 0 | 1.16629E-04 | 0 |
| 14 | -0.579 | -1.22009E-05 | 0 |
| 15 | 0 | 9.35253E-06 | 0 |
| 16 | 0 | -4.21205E-05 | 0 |
| 17 | 0 | 3.29945E-05 | 0 |
| 18 | 0 | 2.14586E-04 | 0 |
| 19 | 0 | 2.96805E-04 | 0 |
| 20 | 0 | 8.17176E-05 | 0 |
| 21 | 0 | -6.90519E-04 | 7.86063E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00030 or the text next to it |
| m | magnification |  | -1.55 |  | 0.0062 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 33.71 | mm | 0.202 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 57.34 | mm | 0.344 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 18.06 | mm | 0.108 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 20.89 | mm | 0.125 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -17.23 | mm | 0.103 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -9.76 | mm | 0.0586 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 13.67 | mm | 0.082 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 33.26 | mm | 0.2 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 16.88 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -15.01 | mm | 0.0901 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -10.64 | mm | 0.0638 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and checked by an AI: rays on the axis and off the axis meet at
  the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it.
- TABLE-US-00101 prints rounded values for this example: working distance 16.18 mm, object height
  3.2 mm, diameter of the stop 10.06 mm, greatest angle of a central ray at the image 24.99 degrees.
  This file gives 16.18, 3.17, 10.09 (filled by the rays at the printed numerical aperture) and
  25.1.

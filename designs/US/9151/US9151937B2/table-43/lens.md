# Microscope objective for a close object, 12 elements, 7.78 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-43
- source: US9151937B2
- example: TABLE-US-00043 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.78
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.78 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.9129 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.668 | 3.43 | 1.84666 / 23.77 | element 1 |
| 2 | -16.839 | 0.79 | air | conic |
| 3 | -14.534 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.753 | 0.35 | air | asphere |
| 5 | 13.429 | 3.98 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -19.967 | 0.1 | air |  |
| 7 | 15.031 | 3.74 | 1.49700 / 81.61 | element 4 |
| 8 | -17.691 | 0.3 | air | asphere |
| 9 | 17.346 | 2.79 | 1.61800 / 63.33 | element 5 |
| 10 | -12.239 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 9.694 | 1.03 | air |  |
| 12 | infinity | 1.14 | air | stop |
| 13 | -19.591 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 7.666 | 2.09 | 1.61800 / 63.33 | element 8 |
| 15 | 39.824 | 5.19 | air |  |
| 16 | 13.644 | 5.65 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -18.626 | 3.78 | air | asphere |
| 18 | 18.113 | 2.84 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -72.883 | 4.98 | air | asphere |
| 20 | -17.228 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 19.172 | 1.78 | air | asphere |
| 22 | -13.391 | 0.84 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 32.664 | 0.8 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.852 | 0 |
| 3 | 0 | 3.99545E-06 |
| 4 | 0 | -1.80111E-04 |
| 5 | 0.023 | -1.98268E-04 |
| 8 | -2.944 | 1.69124E-05 |
| 16 | -0.579 | -6.22198E-05 |
| 17 | 0 | 1.32946E-05 |
| 18 | -1.194 | 2.27221E-07 |
| 19 | 0 | 5.73551E-06 |
| 20 | 0 | 2.95534E-06 |
| 21 | 0 | -1.18942E-06 |
| 22 | 0 | 2.62449E-06 |
| 23 | 0 | -2.59746E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.78 | mm | 0.0311 | printed | TABLE-US-00043 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00043 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.55 | mm | 0.0813 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -12 | mm | 0.072 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.82 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 17 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.05 | mm | 0.0723 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.41 | mm | 0.0445 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -7.57 | mm | 0.0454 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.99 | mm | 0.0899 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 16.82 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 23.13 | mm | 0.139 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -16.89 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -17.68 | mm | 0.106 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.41, 0.34 and 0.22
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.9 mm, object height 3.7
  mm, diameter of the stop 5.86 mm, greatest angle of a central ray at the image 25.01 degrees. This
  file gives 15.91, 3.70, 5.89 (filled by the rays at the printed numerical aperture) and 25.2.

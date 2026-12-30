# Microscope objective for a close object, 12 elements, 5.41 mm, magnification 1.56, NA 0.31

- lens: US9151937B2/table-29
- source: US9151937B2
- example: TABLE-US-00029 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.41
- numerical_aperture: 0.31
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 5.41 mm, the magnification
-1.56 and the numerical aperture on the side of the object 0.31.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.0371 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.31.
- Field: object heights up to 3.1538.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.723 | 3.03 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 149.616 | 0.54 | air | asphere |
| 3 | 19.523 | 3.74 | 1.49700 / 81.61 | element 2, asphere |
| 4 | 156.580 | 0.1 | air |  |
| 5 | 20.438 | 3.5 | 1.49700 / 81.61 | element 3 |
| 6 | -18.183 | 0.15 | air | asphere |
| 7 | -28.405 | 3.65 | 1.61800 / 63.33 | element 4 |
| 8 | -10.074 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | -29.736 | 0.03 | air |  |
| 10 | infinity | 0.98 | air | stop |
| 11 | -37.887 | 0.7 | 1.90366 / 31.32 | element 6 |
| 12 | 10.973 | 3.19 | 1.61800 / 63.33 | element 7 |
| 13 | -29.734 | 5.2 | air |  |
| 14 | 11.850 | 4.46 | 1.49700 / 81.61 | element 8, asphere |
| 15 | 32.907 | 6.37 | air | asphere |
| 16 | -43.174 | 0.7 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -583.895 | 1.39 | air | asphere |
| 18 | 16.200 | 4.17 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -16.507 | 2.96 | air | asphere |
| 20 | -13.189 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 14.167 | 2.41 | air | asphere |
| 22 | -9.282 | 0.5 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 18.028 | 1.2 | air | asphere |
| 24 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.82416E-05 | 0 |
| 2 | 0 | 4.12737E-05 | 0 |
| 3 | 1.92 | -6.92724E-05 | 0 |
| 6 | 0 | 1.06996E-04 | 0 |
| 14 | -0.579 | -5.87534E-05 | 0 |
| 15 | 0 | -1.97727E-04 | 0 |
| 16 | 0 | -3.03525E-04 | 0 |
| 17 | 0 | 2.27302E-08 | 0 |
| 18 | 0 | 1.91296E-05 | 0 |
| 19 | 0 | 1.02712E-04 | 0 |
| 20 | 0 | 9.87048E-11 | 0 |
| 21 | 0 | 9.22769E-11 | 0 |
| 22 | 0 | 9.06991E-11 | 0 |
| 23 | 0 | -8.67255E-04 | 8.57757E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0216 | printed | TABLE-US-00029 or the text next to it |
| m | magnification |  | -1.56 |  | 0.0062 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 36.28 | mm | 0.218 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 44.47 | mm | 0.267 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 19.96 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 23.47 | mm | 0.141 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -21.47 | mm | 0.129 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -9.35 | mm | 0.0561 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 13.37 | mm | 0.0802 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 34.82 | mm | 0.209 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | -93.84 | mm | 0.563 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 14.7 | mm | 0.0882 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -13.63 | mm | 0.0818 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -11.41 | mm | 0.0685 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.43, 0.21 and 0.22
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.04 mm, object height
  3.2 mm, diameter of the stop 10.17 mm, greatest angle of a central ray at the image 24.99 degrees.
  This file gives 16.04, 3.15, 10.21 (filled by the rays at the printed numerical aperture) and
  25.0.

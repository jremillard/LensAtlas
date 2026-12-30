# Microscope objective for a close object, 12 elements, 14.81 mm, magnification 1.4, NA 0.17

- lens: US9151937B2/table-50
- source: US9151937B2
- example: TABLE-US-00050 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.81
- numerical_aperture: 0.17
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 14.81 mm, the magnification
-1.4 and the numerical aperture on the side of the object 0.17.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.5956 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.17.
- Field: object heights up to 3.5143.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.649 | 2.73 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -38.622 | 2.79 | air | asphere |
| 3 | -19.976 | 2.81 | 1.65412 / 39.68 | element 2 |
| 4 | 30.338 | 0.2 | air |  |
| 5 | 20.044 | 4.31 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -18.337 | 0.1 | air |  |
| 7 | 10.677 | 4.3 | 1.49700 / 81.61 | element 4 |
| 8 | 161.939 | 0.12 | air | asphere |
| 9 | 24.169 | 3.23 | 1.61800 / 63.33 | element 5 |
| 10 | -32.541 | 0.71 | 1.72047 / 34.71 | element 6 |
| 11 | 12.119 | 0.91 | air |  |
| 12 | infinity | 0.15 | air | stop |
| 13 | 49.063 | 0.77 | 1.90366 / 31.32 | element 7 |
| 14 | 7.771 | 1.92 | 1.61800 / 63.33 | element 8 |
| 15 | 10.588 | 0.2 | air |  |
| 16 | 6.409 | 4.13 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -23.504 | 1.62 | air | asphere |
| 18 | -223.234 | 0.71 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 6.065 | 7.57 | air | asphere |
| 20 | 20.127 | 3.49 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -9.164 | 2.84 | air | asphere |
| 22 | -13.178 | 0.79 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 11.671 | 9.7 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 5.94361E-05 | 0 |
| 2 | 0 | 5.27712E-05 | 0 |
| 5 | -0.816 | -7.30838E-06 | 0 |
| 8 | 0 | 1.01191E-04 | 0 |
| 16 | -0.579 | -6.69835E-05 | 0 |
| 17 | 0 | -5.31017E-05 | 0 |
| 18 | 0 | -5.11715E-04 | 0 |
| 19 | 0 | -4.64797E-04 | 0 |
| 20 | 0 | -2.9252E-04 | 0 |
| 21 | 0 | 1.24424E-04 | 0 |
| 22 | 0 | 9.16605E-05 | 0 |
| 23 | 0 | -5.17129E-04 | -2.60414E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.81 | mm | 0.0592 | printed | TABLE-US-00050 or the text next to it |
| m | magnification |  | -1.4 |  | 0.0056 | printed | TABLE-US-00050 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 26.68 | mm | 0.16 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -18.02 | mm | 0.108 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 20.01 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 22.79 | mm | 0.137 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 22.94 | mm | 0.138 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -12.18 | mm | 0.0731 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.31 | mm | 0.0619 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 37.48 | mm | 0.225 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 10.62 | mm | 0.0637 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -11.87 | mm | 0.0712 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 11.28 | mm | 0.0677 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -11.47 | mm | 0.0688 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.89, 0.46 and 0.07
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 31.64 mm, object height
  3.5 mm, diameter of the stop 7.84 mm, greatest angle of a central ray at the image 10.94 degrees.
  This file gives 31.60, 3.51, 7.87 (filled by the rays at the printed numerical aperture) and 11.0.

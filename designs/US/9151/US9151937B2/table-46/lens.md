# Microscope objective for a close object, 12 elements, 7.55 mm, magnification 1.33, NA 0.2

- lens: US9151937B2/table-46
- source: US9151937B2
- example: TABLE-US-00046 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.55
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 7.55 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8408 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.023 | 2.8 | 1.84666 / 23.77 | element 1 |
| 2 | -14.922 | 0.95 | air | conic |
| 3 | -12.661 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 52.837 | 0.32 | air | asphere |
| 5 | 34.772 | 2.72 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -16.453 | 0.1 | air |  |
| 7 | 17.240 | 2.71 | 1.49700 / 81.61 | element 4 |
| 8 | -21.457 | 0.3 | air | asphere |
| 9 | 17.407 | 2.53 | 1.61800 / 63.33 | element 5 |
| 10 | -17.609 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 7.015 | 1.23 | air |  |
| 12 | infinity | 0.75 | air | stop |
| 13 | -16.751 | 0.77 | 1.72047 / 34.71 | element 7 |
| 14 | 18.568 | 1.71 | 1.61800 / 63.33 | element 8 |
| 15 | 54.564 | 1.28 | air |  |
| 16 | 16.776 | 3.75 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -8.639 | 15.6 | air | asphere |
| 18 | 12.605 | 2.73 | 1.63490 / 23.88 | element 10, asphere |
| 19 | 175.251 | 2.76 | air | asphere |
| 20 | -17.864 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 246.294 | 1.46 | air | asphere |
| 22 | -11.062 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 16.891 | 1.2 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.471 | 0 |
| 3 | 0 | 1.72263E-04 |
| 4 | 0 | 3.64682E-05 |
| 5 | 13.812 | -1.6567E-04 |
| 8 | -1.177 | 8.11125E-05 |
| 16 | -0.579 | -1.27084E-04 |
| 17 | 0 | 4.62229E-05 |
| 18 | 0.914 | -7.54532E-06 |
| 19 | 0 | 1.97223E-06 |
| 20 | 0 | 4.00526E-07 |
| 21 | 0 | 8.92606E-07 |
| 22 | 0 | 5.45128E-07 |
| 23 | 0 | -3.69544E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.55 | mm | 0.0302 | printed | TABLE-US-00046 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00046 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.79 | mm | 0.0887 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -17.43 | mm | 0.105 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 22.87 | mm | 0.137 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 19.69 | mm | 0.118 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 14.57 | mm | 0.0874 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.88 | mm | 0.0413 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -12.11 | mm | 0.0727 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 44.73 | mm | 0.268 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 12.07 | mm | 0.0724 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.25 | mm | 0.128 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -31.18 | mm | 0.187 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -12.42 | mm | 0.0745 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.15, 0.19 and 0.02
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.82 mm, object height
  3.7 mm, diameter of the stop 5.65 mm, greatest angle of a central ray at the image 25.01 degrees.
  This file gives 15.84, 3.70, 5.68 (filled by the rays at the printed numerical aperture) and 25.2.

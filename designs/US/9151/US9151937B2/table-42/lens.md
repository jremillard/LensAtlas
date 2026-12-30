# Microscope objective for a close object, 14 elements, 5.31 mm, magnification 1.32, NA 0.23

- lens: US9151937B2/table-42
- source: US9151937B2
- example: TABLE-US-00042 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.31
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 14 elements. The focal length is 5.31 mm, the magnification
-1.32 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.1006 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.5985.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.476 | 1.93 | 1.84666 / 23.78 | element 1 |
| 2 | -18.855 | 1 | 1.78800 / 47.37 | element 2 |
| 3 | -25.769 | 5.63 | air |  |
| 4 | -12.272 | 1.63 | 1.58366 / 30.23 | element 3, asphere |
| 5 | 12.511 | 0.1 | air | asphere |
| 6 | 8.053 | 3.59 | 1.49700 / 81.61 | element 4, asphere |
| 7 | -9.092 | 0.1 | air | asphere |
| 8 | 36.029 | 2.41 | 1.61800 / 63.33 | element 5 |
| 9 | -8.000 | 1.85 | 1.72047 / 34.71 | element 6 |
| 10 | 127.453 | 0.79 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 11.461 | 0.6 | 1.90366 / 31.32 | element 7 |
| 13 | 5.817 | 1.6 | 1.53996 / 59.46 | element 8 |
| 14 | 12.210 | 0.1 | air |  |
| 15 | 8.567 | 1.27 | 1.48749 / 70.23 | element 9 |
| 16 | 13.023 | 0.57 | air |  |
| 17 | 12.975 | 1.75 | 1.49700 / 81.61 | element 10 |
| 18 | 21.711 | 0.1 | air |  |
| 19 | 13.032 | 3 | 1.63491 / 23.81 | element 11, asphere |
| 20 | -10.432 | 0.1 | air | asphere |
| 21 | 32.856 | 1.8 | 1.49700 / 81.61 | element 12 |
| 22 | 5.469 | 3.3 | air |  |
| 23 | -8.726 | 3 | 1.84666 / 23.78 | element 13 |
| 24 | -9.698 | 4.14 | air |  |
| 25 | -7.320 | 0.6 | 1.63491 / 23.81 | element 14, asphere |
| 26 | 17.259 | 1.08 | air | asphere |
| 27 | infinity | 0.38 | 1.51641 / 65.06 | filter or cover glass |
| 28 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.20622E-04 | 1.84877E-06 | 0 |
| 5 | 0 | -2.39829E-04 | 1.41106E-06 | 0 |
| 6 | -1.082 | -2.94477E-04 | 2.1588E-06 | 0 |
| 7 | -0.17 | 9.0464E-05 | 1.7438E-06 | 0 |
| 19 | 0 | -1.93247E-04 | -2.53963E-06 | -5.808E-08 |
| 20 | 0 | 3.92431E-04 | -6.94103E-06 | 2.82007E-08 |
| 25 | 0 | 8.84524E-04 | -1.13249E-05 | 3.91153E-07 |
| 26 | 0 | -6.2136E-04 | 1.53368E-05 | -3.89452E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | TABLE-US-00042 or the text next to it |
| m | magnification |  | -1.32 |  | 0.0053 | printed | TABLE-US-00042 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.42 | mm | 0.0925 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -95.25 | mm | 0.572 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -10.36 | mm | 0.0622 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 9.23 | mm | 0.0554 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 10.82 | mm | 0.0649 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -10.39 | mm | 0.0623 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -13.77 | mm | 0.0826 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 18.92 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 46.98 | mm | 0.282 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 60.83 | mm | 0.365 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 9.6 | mm | 0.0576 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -13.5 | mm | 0.081 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 247.7 | mm | 1.49 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -8.02 | mm | 0.0481 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.82, 0.2 and 0.01
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 11.12 mm, object height
  3.6 mm, diameter of the stop 7.6 mm, greatest angle of a central ray at the image 31.28 degrees.
  This file gives 11.10, 3.60, 7.79 (filled by the rays at the printed numerical aperture) and 31.3.

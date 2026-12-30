# Microscope objective for a close object, 11 elements, 11.64 mm, magnification 1.3, NA 0.23

- lens: US9151937B2/table-39
- source: US9151937B2
- example: TABLE-US-00039 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.64
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 11.64 mm, the magnification
-1.3 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.1863 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.7846.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.101 | 3.29 | 1.49700 / 81.61 | element 1, asphere |
| 2 | -1411.511 | 0.81 | air | asphere |
| 3 | -675.554 | 0.86 | 1.50220 / 54.74 | element 2 |
| 4 | 13.373 | 1.32 | air |  |
| 5 | 14.021 | 5.03 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -18.164 | 0.1 | air |  |
| 7 | 14.881 | 3.21 | 1.49700 / 81.61 | element 4 |
| 8 | -54.750 | 0.32 | air | asphere |
| 9 | 50.000 | 3.52 | 1.61800 / 63.33 | element 5 |
| 10 | -18.151 | 1.71 | 1.72047 / 34.71 | element 6 |
| 11 | -3000.000 | 0.5 | air |  |
| 12 | infinity | 0.37 | air | stop |
| 13 | 47.485 | 4.43 | 1.75500 / 52.32 | element 7 |
| 14 | -30.000 | 1.93 | 1.71775 / 32.36 | element 8 |
| 15 | 6.109 | 3.62 | air |  |
| 16 | -7.419 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -8.241 | 0.9 | air | asphere |
| 18 | 12.630 | 4.46 | 1.80610 / 40.40 | element 10, asphere |
| 19 | -59.865 | 3.19 | air | asphere |
| 20 | -14.507 | 1.72 | 1.60614 / 32.96 | element 11, asphere |
| 21 | 19.347 | 1.54 | air | asphere |
| 22 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.55745E-05 | 0 |
| 2 | 0 | 1.15283E-04 | 0 |
| 5 | -0.99 | 1.66321E-05 | 0 |
| 8 | 0 | 1.25514E-04 | 0 |
| 16 | -0.579 | -1.39447E-05 | 0 |
| 17 | 0 | 6.26727E-05 | 0 |
| 18 | 0 | -5.34476E-05 | 0 |
| 19 | 0 | -7.96647E-05 | 0 |
| 20 | 0 | 6.62595E-05 | 0 |
| 21 | 0 | -6.63922E-05 | -4.52844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.64 | mm | 0.0466 | printed | TABLE-US-00039 or the text next to it |
| m | magnification |  | -1.3 |  | 0.0052 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.09 | mm | 0.181 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -26.1 | mm | 0.157 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.79 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 23.91 | mm | 0.143 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 21.98 | mm | 0.132 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -25.35 | mm | 0.152 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 24.96 | mm | 0.15 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -6.92 | mm | 0.0415 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 183.01 | mm | 1.1 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 13.3 | mm | 0.0798 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -13.42 | mm | 0.0805 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.05, 1.06 and 0.06
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 17.18 mm, object height
  3.8 mm, diameter of the stop 6.93 mm, greatest angle of a central ray at the image 10.46 degrees.
  This file gives 17.19, 3.78, 6.94 (filled by the rays at the printed numerical aperture) and 9.8.

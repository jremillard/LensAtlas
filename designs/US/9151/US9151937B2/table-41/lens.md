# Microscope objective for a close object, 13 elements, 5.34 mm, magnification 1.32, NA 0.23

- lens: US9151937B2/table-41
- source: US9151937B2
- example: TABLE-US-00041 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.34
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 5.34 mm, the magnification
-1.32 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.4942 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.5985.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.769 | 1 | 1.78800 / 47.37 | element 1 |
| 2 | 18.855 | 2.85 | 1.84666 / 23.78 | element 2 |
| 3 | -40.476 | 5.37 | air |  |
| 4 | -12.747 | 0.6 | 1.58366 / 30.23 | element 3, asphere |
| 5 | 11.476 | 0.1 | air | asphere |
| 6 | 8.066 | 3.75 | 1.49700 / 81.61 | element 4, asphere |
| 7 | -8.996 | 0.1 | air | asphere |
| 8 | 24.048 | 2.6 | 1.61800 / 63.33 | element 5 |
| 9 | -8.000 | 1 | 1.72047 / 34.71 | element 6 |
| 10 | 26.872 | 1.85 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 9.076 | 0.6 | 1.90366 / 31.32 | element 7 |
| 13 | 5.849 | 1.82 | 1.53996 / 59.46 | element 8 |
| 14 | 16.303 | 1.19 | air |  |
| 15 | 10.078 | 2.13 | 1.49700 / 81.61 | element 9 |
| 16 | 27.029 | 0.1 | air |  |
| 17 | 14.378 | 3 | 1.63491 / 23.81 | element 10, asphere |
| 18 | -11.061 | 0.1 | air | asphere |
| 19 | 30.935 | 1.06 | 1.49700 / 81.61 | element 11 |
| 20 | 5.275 | 2.65 | air |  |
| 21 | -8.961 | 3 | 1.75299 / 26.43 | element 12 |
| 22 | -10.149 | 5.48 | air |  |
| 23 | -7.320 | 0.6 | 1.63491 / 23.81 | element 13, asphere |
| 24 | 17.259 | 1.08 | air | asphere |
| 25 | infinity | 0.38 | 1.51641 / 65.06 | filter or cover glass |
| 26 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.76429E-04 | 6.30527E-07 | 0 |
| 5 | 0 | -2.32457E-04 | -6.86686E-07 | 0 |
| 6 | -1.081 | -2.89278E-04 | 1.34631E-06 | 0 |
| 7 | -0.3 | 4.59425E-05 | 1.4999E-06 | 0 |
| 17 | 0 | -2.67915E-04 | -3.04912E-06 | -1.25579E-07 |
| 18 | 0 | 3.85802E-04 | -8.6976E-06 | -2.98874E-08 |
| 23 | 0 | 8.84524E-04 | -1.13249E-05 | 3.91153E-07 |
| 24 | 0 | -6.2136E-04 | 1.53368E-05 | -3.89452E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | TABLE-US-00041 or the text next to it |
| m | magnification |  | -1.32 |  | 0.0053 | printed | TABLE-US-00041 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -95.25 | mm | 0.572 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 15.53 | mm | 0.0932 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -10.25 | mm | 0.0615 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 9.23 | mm | 0.0554 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 10.02 | mm | 0.0601 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -8.45 | mm | 0.0507 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -19.97 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 15.92 | mm | 0.0955 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 31.04 | mm | 0.186 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 10.32 | mm | 0.0619 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -12.97 | mm | 0.0778 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 1200.49 | mm | 7.2 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -8.02 | mm | 0.0481 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.53, 0.12 and 0.04
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 11.49 mm, object height
  3.6 mm, diameter of the stop 7.6 mm, greatest angle of a central ray at the image 31.5 degrees.
  This file gives 11.49, 3.60, 7.70 (filled by the rays at the printed numerical aperture) and 31.5.

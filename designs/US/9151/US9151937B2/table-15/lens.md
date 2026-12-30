# Microscope objective for a close object, 11 elements, 8.84 mm, magnification 1.05, NA 0.21

- lens: US9151937B2/table-15
- source: US9151937B2
- example: TABLE-US-00015 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.84
- numerical_aperture: 0.21
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 8.84 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.21.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.9811 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.21.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.425 | 1.99 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 26.052 | 2.15 | air | asphere |
| 3 | 78.603 | 2.65 | 1.49700 / 81.61 | element 2 |
| 4 | -23.793 | 0.1 | air |  |
| 5 | 20.854 | 2.93 | 1.49700 / 81.61 | element 3 |
| 6 | -28.805 | 0.97 | air | asphere |
| 7 | 10.233 | 3.22 | 1.61800 / 63.33 | element 4 |
| 8 | -14.403 | 0.7 | 1.72047 / 34.71 | element 5 |
| 9 | 6.263 | 1.54 | air |  |
| 10 | infinity | 2.59 | air | stop |
| 11 | -23.449 | 1.1 | 1.90366 / 31.32 | element 6 |
| 12 | 23.820 | 4.5 | 1.61800 / 63.33 | element 7 |
| 13 | -13.224 | 0.1 | air |  |
| 14 | 20.191 | 4.92 | 1.49700 / 81.61 | element 8, asphere |
| 15 | -12.021 | 2.06 | air | asphere |
| 16 | 16.842 | 2.97 | 1.58364 / 30.30 | element 9, asphere |
| 17 | -61.090 | 2.44 | air | asphere |
| 18 | -13.902 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 22.930 | 2.41 | air | asphere |
| 20 | -7.006 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 42.359 | 2.7 | air | asphere |
| 22 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.14998E-04 | 0 |
| 2 | 0 | 1.87722E-04 | 0 |
| 6 | 0 | 7.02747E-05 | 0 |
| 14 | -0.579 | -8.56059E-05 | 0 |
| 15 | 0 | -4.50576E-05 | 0 |
| 16 | 0 | 6.70751E-05 | 0 |
| 17 | 0 | 3.13794E-05 | 0 |
| 18 | 0 | 3.45712E-04 | 0 |
| 19 | 0 | 3.55414E-04 | 0 |
| 20 | 0 | 2.17628E-04 | 0 |
| 21 | 0 | -2.39642E-04 | -9.62165E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.84 | mm | 0.0354 | printed | TABLE-US-00015 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0047 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 56.21 | mm | 0.337 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 37.07 | mm | 0.222 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 24.83 | mm | 0.149 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 10.19 | mm | 0.0611 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | -5.97 | mm | 0.0358 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -12.93 | mm | 0.0776 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 14.43 | mm | 0.0866 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 15.97 | mm | 0.0958 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 22.94 | mm | 0.138 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -17.31 | mm | 0.104 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -11.21 | mm | 0.0673 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.46, 1.5 and 0.26
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.97 mm, object height
  4.7 mm, diameter of the stop 6.29 mm, greatest angle of a central ray at the image 23.11 degrees.
  This file gives 15.98, 4.69, 6.06 (filled by the rays at the printed numerical aperture) and 23.3.

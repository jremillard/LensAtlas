# Microscope objective for a close object, 12 elements, 6.94 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-35
- source: US9151937B2
- example: TABLE-US-00035 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.94
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 6.94 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.079 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.851 | 3.46 | 1.84666 / 23.77 | element 1 |
| 2 | -16.956 | 0.92 | air | conic |
| 3 | -14.469 | 0.79 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.498 | 0.11 | air | asphere |
| 5 | 11.902 | 3.99 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -24.185 | 0.1 | air |  |
| 7 | 15.502 | 3.62 | 1.49700 / 81.61 | element 4 |
| 8 | -16.536 | 0.1 | air | asphere |
| 9 | 17.521 | 2.82 | 1.61800 / 63.33 | element 5 |
| 10 | -12.188 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 8.905 | 1.29 | air |  |
| 12 | infinity | 0.87 | air | stop |
| 13 | -25.439 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 7.636 | 2.05 | 1.61800 / 63.33 | element 8 |
| 15 | 40.459 | 3.76 | air |  |
| 16 | 12.506 | 4.08 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -25.450 | 4.84 | air | asphere |
| 18 | 16.621 | 2.91 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -45.468 | 5.15 | air | asphere |
| 20 | -11.176 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 28.944 | 1.68 | air | asphere |
| 22 | -16.379 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 19.903 | 0.84 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -3.154 | 0 |
| 3 | 0 | 4.19783E-05 |
| 4 | 0 | -1.40144E-04 |
| 5 | 0.014 | -1.86929E-04 |
| 8 | -4.445 | 2.87986E-05 |
| 16 | -0.579 | 8.24143E-06 |
| 17 | 0 | 2.95157E-05 |
| 18 | -4.329 | 1.98827E-04 |
| 19 | 0 | 1.82474E-04 |
| 20 | 0 | -5.8506E-05 |
| 21 | 0 | 7.89211E-12 |
| 22 | 0 | -1.93685E-04 |
| 23 | 0 | -5.50486E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.94 | mm | 0.0278 | printed | TABLE-US-00035 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00035 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.51 | mm | 0.0811 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -11.84 | mm | 0.071 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 16.66 | mm | 0.1 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.73 | mm | 0.1 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.07 | mm | 0.0724 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.04 | mm | 0.0422 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.08 | mm | 0.0485 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.88 | mm | 0.0893 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 17.5 | mm | 0.105 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 19.53 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -15.02 | mm | 0.0901 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -16.72 | mm | 0.1 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.79, 0.05 and 0.12
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.07 mm, object height
  3.7 mm, diameter of the stop 5.84 mm, greatest angle of a central ray at the image 25 degrees.
  This file gives 16.08, 3.70, 5.92 (filled by the rays at the printed numerical aperture) and 25.1.

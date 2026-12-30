# Microscope objective for a close object, 13 elements, 8.25 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-37
- source: US9151937B2
- example: TABLE-US-00037 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.25
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 8.25 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.317 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.018 | 3.51 | 1.84666 / 23.77 | element 1 |
| 2 | -16.160 | 0.79 | air | conic |
| 3 | -14.606 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 12.706 | 0.3 | air | asphere |
| 5 | 10.540 | 4.39 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -25.094 | 0.1 | air |  |
| 7 | 18.037 | 3.48 | 1.49700 / 81.61 | element 4 |
| 8 | -15.488 | 0.3 | air | asphere |
| 9 | 17.578 | 2.82 | 1.61800 / 63.33 | element 5 |
| 10 | -11.708 | 0.71 | 1.72047 / 34.71 | element 6 |
| 11 | 8.764 | 1.28 | air |  |
| 12 | infinity | 0.86 | air | stop |
| 13 | -50.664 | 1.06 | 1.72047 / 34.71 | element 7 |
| 14 | 6.843 | 3.93 | 1.61800 / 63.33 | element 8 |
| 15 | 22.209 | 3.2 | air |  |
| 16 | 18.515 | 3.84 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -19.905 | 0.36 | air | asphere |
| 18 | 61.312 | 2.44 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -138.576 | 1.98 | air | asphere |
| 20 | 16.819 | 3.04 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -44.496 | 5.21 | air | asphere |
| 22 | -6.697 | 0.83 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 12.737 | 1.65 | air | asphere |
| 24 | 91.429 | 0.7 | 1.53368 / 55.90 | element 13 |
| 25 | 100.508 | 0.51 | air |  |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -3.277 | 0 |
| 3 | 0 | 8.48353E-05 |
| 4 | 0 | -1.01898E-04 |
| 5 | -0.286 | -1.38466E-04 |
| 8 | -5.555 | 4.80018E-05 |
| 16 | -0.579 | 1.25353E-04 |
| 17 | 0 | 2.20448E-04 |
| 18 | 0 | 3.34293E-04 |
| 19 | 0 | 1.43266E-04 |
| 20 | -4.552 | 2.56841E-04 |
| 21 | 0 | 2.84837E-04 |
| 22 | 0 | 2.7306E-04 |
| 23 | 0 | -9.16648E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.25 | mm | 0.033 | printed | TABLE-US-00037 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0063 | printed | TABLE-US-00037 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.48 | mm | 0.0809 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -11.53 | mm | 0.0692 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 15.57 | mm | 0.0934 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 17.36 | mm | 0.104 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 11.81 | mm | 0.0709 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -6.86 | mm | 0.0412 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -8.3 | mm | 0.0498 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 14.58 | mm | 0.0875 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 19.96 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 85.87 | mm | 0.515 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 19.6 | mm | 0.118 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -8.1 | mm | 0.0486 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 1846.69 | mm | 11.1 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.13, 0.95 and 0.01
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.3 mm, object height 3.7
  mm, diameter of the stop 5.87 mm, greatest angle of a central ray at the image 18.64 degrees. This
  file gives 16.32, 3.70, 5.95 (filled by the rays at the printed numerical aperture) and 18.6.

# Microscope objective for a close object, 10 elements, 9.49 mm, magnification 1.05, NA 0.14

- lens: US9151937B2/table-14
- source: US9151937B2
- example: TABLE-US-00014 in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.49
- numerical_aperture: 0.14
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 10 elements. The focal length is 9.49 mm, the magnification
-1.05 and the numerical aperture on the side of the object 0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.9926 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.14.
- Field: object heights up to 4.6857.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.850 | 2.59 | 1.84666 / 23.77 | element 1 |
| 2 | -22.343 | 0.3 | air | conic |
| 3 | -42.136 | 0.5 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 8.363 | 0.45 | air | asphere |
| 5 | 8.022 | 4.21 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -27.821 | 0.1 | air |  |
| 7 | 12.314 | 3.81 | 1.49700 / 81.61 | element 4 |
| 8 | -15.006 | 0.3 | air |  |
| 9 | 15.820 | 2.48 | 1.61800 / 63.33 | element 5 |
| 10 | -16.606 | 0.86 | 1.72047 / 34.71 | element 6 |
| 11 | 5.917 | 1.11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 19.831 | 1.5 | 1.59542 / 57.26 | element 7 |
| 14 | 8.704 | 3.25 | air |  |
| 15 | 30.113 | 2.2 | 1.49700 / 81.61 | element 8, asphere |
| 16 | -129.450 | 1.44 | air | asphere |
| 17 | 11.178 | 3.22 | 1.63490 / 23.88 | element 9, asphere |
| 18 | 69.854 | 2.52 | air | asphere |
| 19 | -11.756 | 1.72 | 1.53368 / 55.90 | element 10, asphere |
| 20 | 28.321 | 2.45 | air | asphere |
| 21 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 22 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -6.782 | 0 |
| 3 | 0 | -1.06326E-04 |
| 4 | 0 | -4.80995E-04 |
| 5 | -1.297 | -2.89846E-04 |
| 15 | -0.579 | -2.76313E-06 |
| 16 | 0 | 4.96403E-06 |
| 17 | 1.161 | -1.96685E-05 |
| 18 | 0 | 9.87207E-06 |
| 19 | 0 | 8.51271E-06 |
| 20 | 0 | -2.32962E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.49 | mm | 0.038 | printed | TABLE-US-00014 or the text next to it |
| m | magnification |  | -1.05 |  | 0.0042 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.3 | mm | 0.11 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -11.91 | mm | 0.0715 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 13.04 | mm | 0.0782 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 14.27 | mm | 0.0856 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 13.5 | mm | 0.081 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -5.96 | mm | 0.0358 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -27.43 | mm | 0.165 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 49.38 | mm | 0.296 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 20.52 | mm | 0.123 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -15.34 | mm | 0.092 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 3.0, 0.68 and 0.34
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 24 mm, object height 4.7
  mm, diameter of the stop 4.32 mm, greatest angle of a central ray at the image 22.84 degrees. This
  file gives 23.99, 4.69, 4.15 (filled by the rays at the printed numerical aperture) and 22.9.

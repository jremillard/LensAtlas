# Microscope objective for a close object, 13 elements, 4.53 mm, magnification 2.55, NA 0.4

- lens: US9151937B2/table-26
- source: US9151937B2
- example: TABLE-US-00026 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.53
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 4.53 mm, the magnification
-2.55 and the numerical aperture on the side of the object 0.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8031 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.4.
- Field: object heights up to 1.9294.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.723 | 2.54 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -51.097 | 0.1 | air | asphere |
| 3 | 36.176 | 0.71 | 1.65412 / 39.68 | element 2 |
| 4 | 20.906 | 0.7 | air |  |
| 5 | 23.037 | 3.88 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -48.688 | 0.1 | air |  |
| 7 | 28.972 | 4.09 | 1.49700 / 81.61 | element 4 |
| 8 | -14.465 | 0.1 | air | asphere |
| 9 | -30.479 | 2.71 | 1.61800 / 63.33 | element 5 |
| 10 | -11.008 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | -45.001 | 0 | air |  |
| 12 | infinity | 0.36 | air | stop |
| 13 | 142.278 | 0.7 | 1.90366 / 31.32 | element 7 |
| 14 | 7.974 | 3.29 | 1.61800 / 63.33 | element 8 |
| 15 | 42.037 | 0.1 | air |  |
| 16 | 9.420 | 4.5 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 50.449 | 11.08 | air | asphere |
| 18 | -10.686 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 14.658 | 2.13 | air | asphere |
| 20 | 8.921 | 3.26 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -11.441 | 2.2 | air | asphere |
| 22 | -6.836 | 0.7 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 17.063 | 2.85 | air | asphere |
| 24 | -7.530 | 1.89 | 1.53368 / 55.90 | element 13, asphere |
| 25 | -23.262 | 1.2 | air | asphere |
| 26 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.15858E-05 | 0 |
| 2 | 0 | 5.89518E-05 | 0 |
| 5 | 1.031 | 4.92091E-05 | 0 |
| 8 | 0 | 1.43893E-04 | 0 |
| 16 | -0.579 | 1.23991E-05 | 0 |
| 17 | 0 | -1.44605E-04 | 0 |
| 18 | 0 | -9.44986E-05 | 0 |
| 19 | 0 | 2.20099E-08 | 0 |
| 20 | 0 | -2.0997E-04 | 0 |
| 21 | 0 | 1.31063E-04 | 0 |
| 22 | 0 | -4.92137E-11 | 0 |
| 23 | 0 | -3.04317E-10 | 0 |
| 24 | 0 | -4.31877E-12 | 0 |
| 25 | 0 | -1.03058E-03 | -5.12548E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00026 or the text next to it |
| m | magnification |  | -2.55 |  | 0.01 | printed | TABLE-US-00026 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.17 | mm | 0.151 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -77.15 | mm | 0.463 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 32.04 | mm | 0.192 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 20.04 | mm | 0.12 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 26.48 | mm | 0.159 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -20.4 | mm | 0.122 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -9.37 | mm | 0.0562 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 15.36 | mm | 0.0922 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 22.49 | mm | 0.135 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -12.32 | mm | 0.0739 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 9.13 | mm | 0.0548 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -9.73 | mm | 0.0584 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -21.78 | mm | 0.131 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 4.07, 1.66 and 0.35
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 15.8 mm, object height 1.9
  mm, diameter of the stop 12.92 mm, greatest angle of a central ray at the image 14.87 degrees.
  This file gives 15.80, 1.93, 12.97 (filled by the rays at the printed numerical aperture) and
  14.9.

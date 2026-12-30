# Microscope objective for a close object, 11 elements, 8.73 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-36
- source: US9151937B2
- example: TABLE-US-00036 in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.73
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 11 elements. The focal length is 8.73 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.1647 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.714 | 3.44 | 1.84666 / 23.77 | element 1 |
| 2 | -16.452 | 0.92 | air | conic |
| 3 | -14.367 | 0.7 | 1.58364 / 30.30 | element 2, asphere |
| 4 | 13.393 | 0.36 | air | asphere |
| 5 | 12.942 | 3.94 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -22.078 | 0.1 | air |  |
| 7 | 13.900 | 3.96 | 1.49700 / 81.61 | element 4 |
| 8 | -17.689 | 0.3 | air | asphere |
| 9 | 17.537 | 2.78 | 1.61800 / 63.33 | element 5 |
| 10 | -13.673 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 9.167 | 1.3 | air |  |
| 12 | infinity | 0.93 | air | stop |
| 13 | -18.729 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 7.839 | 2.04 | 1.61800 / 63.33 | element 8 |
| 15 | 43.718 | 4.7 | air |  |
| 16 | 11.769 | 4.45 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -21.669 | 4.26 | air | asphere |
| 18 | 14.851 | 2.87 | 1.63490 / 23.88 | element 10, asphere |
| 19 | -125.046 | 5.08 | air | asphere |
| 20 | -7.502 | 0.7 | 1.53368 / 55.90 | element 11, asphere |
| 21 | 12.654 | 2.99 | air | asphere |
| 22 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 23 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -2.632 | 0 |
| 3 | 0 | 2.85023E-05 |
| 4 | 0 | -1.67992E-04 |
| 5 | -0.266 | -1.93461E-04 |
| 8 | -4.885 | -9.96312E-06 |
| 16 | -0.579 | 1.15323E-05 |
| 17 | 0 | 8.61252E-05 |
| 18 | -1.042 | 5.95706E-05 |
| 19 | 0 | 8.80359E-05 |
| 20 | 0 | 4.18334E-04 |
| 21 | 0 | -2.24974E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.73 | mm | 0.0349 | printed | TABLE-US-00036 or the text next to it |
| m | magnification |  | -1.33 |  | 0.0053 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.83 | mm | 0.083 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -11.77 | mm | 0.0706 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 17.05 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 16.34 | mm | 0.098 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 12.87 | mm | 0.0772 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -7.52 | mm | 0.0451 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -7.59 | mm | 0.0455 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 15.13 | mm | 0.0908 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 16.05 | mm | 0.0963 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.08 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -8.72 | mm | 0.0523 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.54, 0.06 and 0.13
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 16.16 mm, object height
  3.7 mm, diameter of the stop 5.94 mm, greatest angle of a central ray at the image 20.87 degrees.
  This file gives 16.16, 3.70, 5.96 (filled by the rays at the printed numerical aperture) and 21.0.

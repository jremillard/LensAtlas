# Microscope objective for a close object, 13 elements, 7.72 mm, magnification 1.56, NA 0.2

- lens: US9151937B2/table-56
- source: US9151937B2
- example: TABLE-US-00056 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.72
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 7.72 mm, the magnification
-1.56 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 24.7629 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.1538.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.916 | 1.51 | 1.60999 / 27.48 | element 1 |
| 2 | 44.302 | 0 | 1001 / -3.45 | diffractive layer |
| 3 | 44.30278 | 0.2 | 1.63762 / 34.21 | element 2 |
| 4 | 44.214 | 0.75 | air |  |
| 5 | 11.892 | 4.5 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -75.023 | 0.1 | air |  |
| 7 | 16.979 | 2.78 | 1.49700 / 81.61 | element 4 |
| 8 | 35.199 | 0.71 | air | asphere |
| 9 | 19.063 | 2.75 | 1.61800 / 63.33 | element 5 |
| 10 | -18.581 | 0.77 | 1.72047 / 34.71 | element 6 |
| 11 | 33.626 | 1.26 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 29.197 | 0.83 | 1.90366 / 31.32 | element 7 |
| 14 | 5.383 | 1.47 | 1.61800 / 63.33 | element 8 |
| 15 | 9.288 | 0.91 | air |  |
| 16 | 6.872 | 3.01 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 12.602 | 1.91 | air | asphere |
| 18 | -9.053 | 3.06 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -10.553 | 0.91 | air | asphere |
| 20 | 12.072 | 3.9 | 1.58364 / 30.30 | element 11, asphere |
| 21 | -24.825 | 1.94 | air | asphere |
| 22 | -19.526 | 1.01 | 1.49700 / 81.61 | element 12, asphere |
| 23 | 11.127 | 7.48 | air | asphere |
| 24 | -59.537 | 1.12 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 19.034 | 1.1 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -0.513 | -1.39397E-05 | 0 |
| 8 | 0 | 7.69283E-05 | 0 |
| 16 | -0.579 | -1.27245E-04 | 0 |
| 17 | 0 | -2.00147E-04 | 0 |
| 18 | 0 | -1.96482E-04 | 0 |
| 19 | 0 | -5.46173E-07 | 0 |
| 20 | 0 | -4.97701E-05 | 0 |
| 21 | 0 | 5.00869E-05 | 0 |
| 22 | 0 | -1.31586E-04 | 0 |
| 23 | 0 | -1.81687E-04 | 0 |
| 24 | 0 | -3.30547E-04 | 0 |
| 25 | 0 | -3.69284E-04 | -2.84789E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.72 | mm | 0.0311 | printed | TABLE-US-00056 or the text next to it |
| m | magnification |  | -1.56 |  | 0.013 | printed | TABLE-US-00056 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.02 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 62.82 | mm | 0.377 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 15.66 | mm | 0.094 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -16.51 | mm | 0.0991 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -7.43 | mm | 0.0446 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 18.11 | mm | 0.109 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 25.89 | mm | 0.155 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -396.91 | mm | 2.38 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 14.48 | mm | 0.0869 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -14.11 | mm | 0.0847 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints a focal length of 7.72 mm. An earlier version of this file gave 7.78 mm, the
  value without the diffractive layer.
- Surface 2 is a diffractive surface. The patent writes it as a layer without thickness and with
  index 1001 (ultra-high index method). An earlier version of this file took the layer as air, which
  left out its power.
- The power of the layer is in the tiny difference between the radii of surfaces 2 and 3. The patent
  prints both with 3 decimals (44.302 and 44.303), too few for it. The radius of surface 3 was
  calculated from the focal length of the first lens unit (12.26 mm in TABLE-US-00101) and from that
  of the whole lens. The two agree, and the result rounds to the printed value within one unit of
  the last digit. The printed magnification and working distance then follow as well.
- The object distance is calculated so that the image falls on the printed image plane. Rays from
  the middle of the object at 100, 70 and 40 percent of the aperture miss the image point by 0.7,
  0.1 and 0.0 micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 24.76 mm, object height
  3.1 mm, diameter of the stop 7.44 mm, greatest angle of a central ray at the image 20.33 degrees.
  This file gives 24.76, 3.15, 6.83 (filled by the rays at the printed numerical aperture) and 20.4.

# Microscope objective for a close object, 13 elements, 9.33 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-58
- source: US9151937B2
- example: TABLE-US-00058 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.33
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 9.33 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 29.7441 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.262 | 3.28 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 191.812 | 1.33 | air | asphere |
| 3 | 53.883 | 0.5 | 1.62588 / 35.70 | element 2 |
| 4 | 14.902 | 0.14 | air |  |
| 5 | 13.978 | 5.96 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -29.978 | 0.1 | air |  |
| 7 | 15.765 | 3.37 | 1.49700 / 81.61 | element 4 |
| 8 | 510.224 | 0.1 | air | asphere |
| 9 | 32.798 | 3.12 | 1.61800 / 63.33 | element 5 |
| 10 | -19.809 | 0.5 | 1.72047 / 34.71 | element 6 |
| 11 | 12.325 | 1.78 | air |  |
| 12 | infinity | 0.78 | air | stop |
| 13 | -140.812 | 0.5 | 1.90366 / 31.32 | element 7 |
| 14 | 9.869 | 2.61 | 1.61800 / 63.33 | element 8 |
| 15 | 113.862 | 2.42 | air |  |
| 16 | 11.277 | 3.74 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -59.524 | 8.1 | air | asphere |
| 18 | -3485.657 | 0.7 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 9.598 | 0.46 | air | asphere |
| 20 | 9.139 | 5.57 | 1.60999 / 27.48 | element 11 |
| 21 | -16.931 | 0 | 1001 / -3.45 | diffractive layer |
| 22 | -16.931503 | 0.2 | 1.63762 / 34.21 | element 12 |
| 23 | -49.525 | 3.11 | air |  |
| 24 | -7.878 | 1.91 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 24.022 | 3.3 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.21996E-05 | 0 |
| 2 | 0 | 2.73727E-05 | 0 |
| 5 | -0.165 | -1.1971E-05 | 0 |
| 8 | 0 | 3.40041E-05 | 0 |
| 16 | -0.579 | -1.81901E-05 | 2.18274E-07 |
| 17 | 0 | -9.14712E-05 | 5.79438E-07 |
| 18 | 0 | -2.04464E-04 | 0 |
| 19 | 0 | 3.63528E-05 | 0 |
| 24 | 0 | -3.43309E-05 | 0 |
| 25 | 0 | -4.64396E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.33 | mm | 0.0379 | printed | TABLE-US-00058 or the text next to it |
| m | magnification |  | -1.33 |  | 0.013 | printed | TABLE-US-00058 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 30.99 | mm | 0.186 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -33.07 | mm | 0.198 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 20.09 | mm | 0.121 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 32.66 | mm | 0.196 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 20.45 | mm | 0.123 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -10.48 | mm | 0.0629 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -10.19 | mm | 0.0611 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 17.32 | mm | 0.104 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 19.42 | mm | 0.117 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -19.26 | mm | 0.116 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints a focal length of 9.33 mm. An earlier version of this file gave 9.47 mm, the
  value without the diffractive layer.
- Surface 21 is a diffractive surface. The patent writes it as a layer without thickness and with
  index 1001 (ultra-high index method). An earlier version of this file took the layer as air, which
  left out its power.
- The power of the layer is in the tiny difference between the radii of surfaces 21 and 22. The
  patent prints both with 3 decimals (-16.931 and -16.932), too few for it. The radius of surface 22
  was calculated from the focal length of the second lens unit (-44.18 mm in TABLE-US-00101) and
  from that of the whole lens. The two agree, and the result rounds to the printed value within one
  unit of the last digit. The printed magnification and working distance then follow as well.
- The object distance is calculated so that the image falls on the printed image plane. Rays from
  the middle of the object at 100, 70 and 40 percent of the aperture miss the image point by 2.5,
  0.4 and 0.1 micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 29.74 mm, object height
  3.7 mm, diameter of the stop 9.84 mm, greatest angle of a central ray at the image 18.64 degrees.
  This file gives 29.74, 3.70, 9.46 (filled by the rays at the printed numerical aperture) and 18.7.

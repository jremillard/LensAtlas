# Microscope objective for a close object, 13 elements, 10.62 mm, magnification 1.33, NA 0.23

- lens: US9151937B2/table-60
- source: US9151937B2
- example: TABLE-US-00060 in text.md
- type: microscope objective
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.62
- numerical_aperture: 0.23
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 13 elements. The focal length is 10.62 mm, the magnification
-1.33 and the numerical aperture on the side of the object 0.23.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 29.7847 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.23.
- Field: object heights up to 3.6992.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.853 | 3.59 | 1.84666 / 23.77 | element 1, asphere |
| 2 | -228.348 | 0.3 | air | asphere |
| 3 | 34.422 | 0.7 | 1.62588 / 35.70 | element 2 |
| 4 | 14.782 | 0.3 | air |  |
| 5 | 12.104 | 6.41 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -35.889 | 0.3 | air |  |
| 7 | -49.464 | 0.2 | 1.63762 / 34.21 | element 4 |
| 8 | -49.078 | 0 | 1001 / -3.45 | diffractive layer |
| 9 | -49.077189 | 0.7 | 1.60999 / 27.48 | element 5 |
| 10 | -60.906 | 0.3 | air |  |
| 11 | 16.056 | 4.14 | 1.61800 / 63.33 | element 6 |
| 12 | -51.065 | 0.7 | 1.72047 / 34.71 | element 7 |
| 13 | 11.329 | 1.5 | air |  |
| 14 | infinity | -0.25 | air | stop |
| 15 | 29.773 | 0.7 | 1.90366 / 31.32 | element 8 |
| 16 | 8.337 | 3.21 | 1.61800 / 63.33 | element 9 |
| 17 | 36.482 | 1.31 | air |  |
| 18 | 10.000 | 3.43 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 108.943 | 5.3 | air | asphere |
| 20 | -760.614 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 12.153 | 8.57 | air | asphere |
| 22 | 10.932 | 4.26 | 1.58364 / 30.30 | element 12, asphere |
| 23 | -46.469 | 4.54 | air | asphere |
| 24 | -10.332 | 0.75 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 15.919 | 2.85 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.77276E-06 | 0 |
| 2 | 0 | 1.67764E-05 | 0 |
| 5 | -0.659 | 1.08105E-05 | 0 |
| 18 | -0.579 | 5.63637E-06 | 5.19107E-07 |
| 19 | 0 | 2.26706E-06 | 6.14099E-07 |
| 20 | 0 | -3.93066E-06 | 0 |
| 21 | 0 | 1.90962E-06 | 0 |
| 22 | 0 | -3.81502E-05 | 0 |
| 23 | 0 | 2.47354E-06 | 0 |
| 24 | 0 | 7.91457E-06 | 1.44833E-06 |
| 25 | 0 | -1.11135E-05 | -2.19459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.62 | mm | 0.0659 | printed | TABLE-US-00060 or the text next to it |
| m | magnification |  | -1.33 |  | 0.01 | printed | TABLE-US-00060 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.31 | mm | 0.194 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | -41.97 | mm | 0.252 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 19.06 | mm | 0.114 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 20.24 | mm | 0.121 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -12.81 | mm | 0.0769 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -13.01 | mm | 0.0781 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 16.75 | mm | 0.101 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 21.9 | mm | 0.131 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -24.06 | mm | 0.144 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 15.59 | mm | 0.0935 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -11.62 | mm | 0.0697 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Surface 8 is a diffractive surface. The patent writes it as a layer without thickness and with
  index 1001 (ultra-high index method). An earlier version of this file took the layer as air, which
  left out its power.
- The power of the layer is in the tiny difference between the radii of surfaces 8 and 9. The patent
  prints both with 3 decimals (-49.078 and -49.077), too few for it. The radius of surface 9 was
  calculated from the focal length of the first lens unit (18.97 mm in TABLE-US-00101) and from that
  of the whole lens. The two agree, and the result rounds to the printed value within one unit of
  the last digit. The printed magnification and working distance then follow as well.
- The object distance is calculated so that the image falls on the printed image plane. Rays from
  the middle of the object at 100, 70 and 40 percent of the aperture miss the image point by 3.9,
  0.4 and 0.3 micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 29.8 mm, object height 3.7
  mm, diameter of the stop 10.87 mm, greatest angle of a central ray at the image 16.87 degrees.
  This file gives 29.78, 3.70, 10.06 (filled by the rays at the printed numerical aperture) and
  16.9.

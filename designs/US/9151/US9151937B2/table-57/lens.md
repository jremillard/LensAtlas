# Microscope objective for a close object, 12 elements, 8.33 mm, magnification 1.6, NA 0.2

- lens: US9151937B2/table-57
- source: US9151937B2
- example: TABLE-US-00057 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.33
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 12 elements. The focal length is 8.33 mm, the magnification
-1.6 and the numerical aperture on the side of the object 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.7127 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Field: object heights up to 3.075.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.849 | 2.81 | 1.84666 / 23.77 | element 1, asphere |
| 2 | 24.251 | 1.16 | air | asphere |
| 3 | 11.029 | 2.65 | 1.49700 / 81.61 | element 2, asphere |
| 4 | -159.692 | 0.1 | air |  |
| 5 | 24.766 | 1.11 | 1.60999 / 27.48 | element 3 |
| 6 | 25.004 | 0 | 1001 / -3.45 | diffractive layer |
| 7 | 25.004394 | 0.2 | 1.63762 / 34.21 | element 4 |
| 8 | 24.343 | 0.11 | air |  |
| 9 | 16.634 | 2.86 | 1.61800 / 63.33 | element 5 |
| 10 | -14.550 | 0.72 | 1.72047 / 34.71 | element 6 |
| 11 | 28.345 | 0.47 | air |  |
| 12 | infinity | -0.05 | air | stop |
| 13 | 28.631 | 0.72 | 1.90366 / 31.32 | element 7 |
| 14 | 6.286 | 1.64 | 1.61800 / 63.33 | element 8 |
| 15 | 14.078 | 5.35 | air |  |
| 16 | 7.582 | 3.02 | 1.49700 / 81.61 | element 9, asphere |
| 17 | 14.928 | 8 | air | asphere |
| 18 | 15.671 | 3.78 | 1.58364 / 30.30 | element 10, asphere |
| 19 | -20.144 | 1.79 | air | asphere |
| 20 | -10.482 | 0.7 | 1.49700 / 81.61 | element 11, asphere |
| 21 | 8.846 | 3.5 | air | asphere |
| 22 | 13.317 | 2.28 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 9.855 | 2.7 | air | asphere |
| 24 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 25 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.89575E-05 | 0 |
| 2 | 0 | 2.05342E-05 | 0 |
| 3 | -1.001 | -2.79051E-05 | 0 |
| 16 | -0.579 | -9.97074E-05 | 0 |
| 17 | 0 | 4.56155E-05 | 0 |
| 18 | 0 | -1.55616E-04 | 0 |
| 19 | 0 | -9.53455E-05 | 0 |
| 20 | 0 | 6.03104E-05 | 0 |
| 21 | 0 | 5.76196E-05 | 0 |
| 22 | 0 | 5.52326E-05 | 0 |
| 23 | 0 | -1.67453E-04 | -3.57134E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.33 | mm | 0.0335 | printed | TABLE-US-00057 or the text next to it |
| m | magnification |  | -1.6 |  | 0.017 | printed | TABLE-US-00057 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 39.79 | mm | 0.239 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 20.87 | mm | 0.125 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 13.01 | mm | 0.0781 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -13.25 | mm | 0.0795 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -9.05 | mm | 0.0543 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | 17.01 | mm | 0.102 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 27.28 | mm | 0.164 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 15.71 | mm | 0.0943 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | -9.54 | mm | 0.0572 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -92.1 | mm | 0.553 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints a focal length of 8.33 mm. An earlier version of this file gave 8.38 mm, the
  value without the diffractive layer.
- Surface 6 is a diffractive surface. The patent writes it as a layer without thickness and with
  index 1001 (ultra-high index method). An earlier version of this file took the layer as air, which
  left out its power.
- The power of the layer is in the tiny difference between the radii of surfaces 6 and 7. The patent
  prints both with 3 decimals (25.004 and 25.005), too few for it. The radius of surface 7 was
  calculated from the focal length of the first lens unit (12.68 mm in TABLE-US-00101) and from that
  of the whole lens. The two agree, and the result rounds to the printed value within one unit of
  the last digit. The printed magnification and working distance then follow as well.
- The object distance is calculated so that the image falls on the printed image plane. Rays from
  the middle of the object at 100, 70 and 40 percent of the aperture miss the image point by 0.5,
  0.0 and 0.1 micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 23.71 mm, object height
  3.1 mm, diameter of the stop 8.16 mm, greatest angle of a central ray at the image 18.96 degrees.
  This file gives 23.71, 3.08, 7.50 (filled by the rays at the printed numerical aperture) and 19.0.

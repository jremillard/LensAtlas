# Microscope objective for a close object, 15 elements, 9.91 mm, magnification 1.32, NA 0.33

- lens: US9151937B2/table-83
- source: US9151937B2
- example: TABLE-US-00083 in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.91
- numerical_aperture: 0.33
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 15 elements. The focal length is 9.91 mm, the magnification
-1.32 and the numerical aperture on the side of the object 0.33.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.3234 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.33.
- Field: object heights up to 8.197.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.255 | 2.6 | 1.53368 / 55.90 | element 1, asphere |
| 2 | -14.196 | 1.24 | air | asphere |
| 3 | 101.410 | 6.01 | 1.84666 / 23.77 | element 2, asphere |
| 4 | -20.773 | 6.49 | air | asphere |
| 5 | -16.458 | 1.5 | 1.58364 / 30.30 | element 3, asphere |
| 6 | 115.582 | 0.05 | air | asphere |
| 7 | 25.167 | 4.74 | 1.49700 / 81.61 | element 4, asphere |
| 8 | -58.962 | 0.05 | air | asphere |
| 9 | 108.206 | 3.9 | 1.49700 / 81.61 | element 5, asphere |
| 10 | -18.035 | 2.69 | air | asphere |
| 11 | 262.420 | 3.93 | 1.61800 / 63.33 | element 6 |
| 12 | -14.956 | 0.59 | 1.72047 / 34.71 | element 7 |
| 13 | 30.541 | 6.11 | air |  |
| 14 | infinity | 1.38 | air | stop |
| 15 | -26.136 | 0.63 | 1.72047 / 34.71 | element 8 |
| 16 | 63.605 | 2.51 | 1.61800 / 63.33 | element 9 |
| 17 | -37.610 | 0.05 | air |  |
| 18 | 76.408 | 4.37 | 1.49700 / 81.61 | element 10, asphere |
| 19 | -22.777 | 0.05 | air | asphere |
| 20 | 44.456 | 5.2 | 1.49700 / 81.61 | element 11, asphere |
| 21 | -44.738 | 3.37 | air | asphere |
| 22 | -32.651 | 0.69 | 1.58364 / 30.30 | element 12, asphere |
| 23 | -325.190 | 0.05 | air | asphere |
| 24 | 27.615 | 4.73 | 1.63490 / 23.88 | element 13, asphere |
| 25 | -102.253 | 19.8 | air | asphere |
| 26 | -14.459 | 0.7 | 1.53368 / 55.90 | element 14, asphere |
| 27 | -111.000 | 2.16 | air | asphere |
| 28 | -17.656 | 1.1 | 1.53368 / 55.90 | element 15, asphere |
| 29 | 110.376 | 1.2 | air | asphere |
| 30 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.539 | 1.48943E-05 | -3.89277E-07 | -3.16495E-10 |
| 2 | -2.553 | 8.2643E-05 | -3.70903E-07 | -4.3529E-10 |
| 3 | 0 | 5.57538E-06 | 3.09183E-09 | -7.06884E-12 |
| 4 | -0.148 | 1.09741E-05 | 4.10988E-08 | -1.79459E-11 |
| 5 | -0.223 | 2.76548E-06 | 9.37309E-08 | 1.06388E-10 |
| 6 | -29.473 | -5.12018E-06 | -1.66723E-08 | 2.66467E-10 |
| 7 | -2.649 | 2.86256E-06 | 6.93196E-08 | 2.245E-10 |
| 8 | 0 | 4.46646E-06 | 2.43563E-08 | 0 |
| 9 | 0 | -6.36933E-06 | -6.2724E-09 | 0 |
| 10 | -3.004 | 8.21883E-06 | 8.91877E-08 | 6.92116E-11 |
| 18 | 0 | 5.1061E-06 | -7.42857E-08 | -1.54961E-11 |
| 19 | 0 | 3.08416E-06 | 2.252E-08 | -1.04E-10 |
| 20 | 0 | 4.03758E-06 | 3.78128E-09 | -8.78028E-11 |
| 21 | 0.001 | -8.30957E-06 | -7.7792E-08 | -7.0665E-12 |
| 22 | 0 | 1.08913E-06 | -3.06879E-08 | -1.47637E-11 |
| 23 | -1487.5 | 1.34349E-06 | 1.87699E-08 | 1.46137E-11 |
| 24 | -1.292 | 4.79292E-06 | 9.60595E-10 | 1.17371E-10 |
| 25 | -27.655 | 6.98089E-06 | 1.06437E-08 | 0 |
| 26 | -0.383 | -7.30149E-05 | 4.72395E-07 | -3.56824E-09 |
| 27 | 0 | 3.5915E-05 | -3.31847E-07 | -8.89867E-10 |
| 28 | 0 | 5.68566E-05 | 0 | 0 |
| 29 | -1058.583 | -1.2643E-04 | -5.45019E-09 | 6.66594E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.91 | mm | 0.0396 | printed | TABLE-US-00083 or the text next to it |
| m | magnification |  | -1.32 |  | 0.0053 | printed | TABLE-US-00083 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -43.59 | mm | 0.262 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 20.83 | mm | 0.125 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | -24.58 | mm | 0.147 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 36.17 | mm | 0.217 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 31.43 | mm | 0.189 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | 23.02 | mm | 0.138 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | -13.86 | mm | 0.0832 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -25.64 | mm | 0.154 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 38.61 | mm | 0.232 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | 35.83 | mm | 0.215 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 45.75 | mm | 0.275 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | -62.24 | mm | 0.373 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | 34.74 | mm | 0.208 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | -31.23 | mm | 0.187 | printed | TABLE-US-00101 |
| f_element15 | focal length of element 15 in air |  | -28.44 | mm | 0.171 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 10.77, 0.19 and 1.34
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 6.33 mm, object height 8.2
  mm, diameter of the stop 16.65 mm, greatest angle of a central ray at the image 25.15 degrees.
  This file gives 6.32, 8.20, 16.53 (filled by the rays at the printed numerical aperture) and 24.8.

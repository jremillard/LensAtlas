# Microscope objective for a close object, 19 elements, 3.6 mm, magnification 3.54, NA 0.8

- lens: US9151937B2/table-73
- source: US9151937B2
- example: TABLE-US-00073 in text.md
- type: microscope objective
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.6
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Optical system and optical
instrument, image pickup apparatus, and image pickup system using the same". It images a close
object directly onto a sensor. It has 19 elements. The focal length is 3.6 mm, the magnification
-3.54 and the numerical aperture on the side of the object 0.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.2734 from surface 1.
- Stop: surface 20.
- Numerical aperture at the object 0.8.
- Field: object heights up to 2.0876.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.282 | 4.79 | 1.58364 / 30.30 | element 1, asphere |
| 2 | 463.655 | 0.15 | air | asphere |
| 3 | -56.383 | 3.04 | 1.53368 / 55.90 | element 2, asphere |
| 4 | -22.798 | 0.05 | air | asphere |
| 5 | 52.768 | 3.31 | 1.53368 / 55.90 | element 3, asphere |
| 6 | -30.496 | 0.05 | air | asphere |
| 7 | 99.502 | 4.3 | 1.53368 / 55.90 | element 4, asphere |
| 8 | -15.870 | 0.05 | air | asphere |
| 9 | 55.361 | 2.56 | 1.53368 / 55.90 | element 5, asphere |
| 10 | -40.687 | 0.05 | air | asphere |
| 11 | -41.002 | 0.7 | 1.58364 / 30.30 | element 6, asphere |
| 12 | -132.635 | 0.05 | air | asphere |
| 13 | -197.895 | 2.52 | 1.63490 / 23.88 | element 7, asphere |
| 14 | -19.020 | 0.05 | air | asphere |
| 15 | -24.922 | 0.7 | 1.58364 / 30.30 | element 8, asphere |
| 16 | 37.592 | 0.05 | air | asphere |
| 17 | 32.596 | 6.26 | 1.49700 / 81.61 | element 9 |
| 18 | -15.766 | 0.7 | 1.72047 / 34.71 | element 10 |
| 19 | -483.885 | 0.05 | air |  |
| 20 | infinity | 0 | air | stop |
| 21 | 31.326 | 1.93 | 1.53368 / 55.90 | element 11, asphere |
| 22 | 336.567 | 0.43 | air | asphere |
| 23 | 129.510 | 5.53 | 1.49700 / 81.61 | element 12 |
| 24 | -16.383 | 0.69 | 1.72047 / 34.71 | element 13 |
| 25 | 44.942 | 5.29 | 1.49700 / 81.61 | element 14 |
| 26 | -28.775 | 10.44 | air |  |
| 27 | 43.477 | 3.2 | 1.84666 / 23.78 | element 15, asphere |
| 28 | 108.100 | 8.65 | air | asphere |
| 29 | 13.858 | 7.47 | 1.53368 / 55.90 | element 16, asphere |
| 30 | -48.612 | 1.07 | air | asphere |
| 31 | 26.460 | 6.21 | 1.53368 / 55.90 | element 17, asphere |
| 32 | 4.837 | 7.57 | air | asphere |
| 33 | -354.887 | 1.05 | 1.53368 / 55.90 | element 18, asphere |
| 34 | -13.673 | 1.18 | air | asphere |
| 35 | -10.332 | 1.47 | 1.53368 / 55.90 | element 19, asphere |
| 36 | 10.221 | 2 | air | asphere |
| 37 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 38 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -3.208 | -4.00276E-04 | -1.0779E-05 | -1.87287E-08 |
| 2 | 7.798 | -2.75758E-04 | 2.10308E-08 | -1.33321E-08 |
| 3 | -18.91 | -2.56423E-05 | 8.98086E-08 | -7.50836E-10 |
| 4 | 4.218 | -8.97703E-05 | 6.3463E-09 | 1.59473E-10 |
| 5 | 2.825 | 4.35005E-06 | -3.43208E-07 | 1.63947E-09 |
| 6 | -1 | -2.5646E-06 | 2.06882E-08 | 5.97876E-10 |
| 7 | -1 | -3.77951E-06 | -6.33826E-09 | 6.94696E-10 |
| 8 | -1.945 | 3.71988E-06 | -6.66431E-08 | 2.51358E-09 |
| 9 | -18.446 | -4.05634E-05 | -2.46856E-07 | 2.65735E-09 |
| 10 | -1 | 1.06948E-06 | 9.57333E-09 | 3.53159E-11 |
| 11 | -1 | 9.00548E-08 | 1.08965E-08 | 2.56428E-11 |
| 12 | -25.185 | 1.20782E-05 | 3.66535E-07 | -1.92641E-09 |
| 13 | 9.934 | -5.5848E-06 | 3.40383E-07 | -7.89811E-10 |
| 14 | 0.011 | 6.84867E-05 | 2.15623E-08 | 3.28107E-09 |
| 15 | 2.072 | 1.58083E-05 | 1.06906E-07 | 3.45403E-09 |
| 16 | -5.656 | -8.90526E-05 | -2.43611E-07 | 1.7151E-09 |
| 21 | 0.012 | -4.6035E-06 | -1.00301E-07 | 1.22359E-09 |
| 22 | -1157.205 | 2.04437E-05 | 1.78478E-07 | 1.9641E-10 |
| 27 | 0.32 | -1.8928E-06 | -5.8357E-08 | 1.95523E-10 |
| 28 | -177.199 | -1.76597E-05 | -2.74436E-08 | 1.63913E-10 |
| 29 | -1.424 | -4.44964E-05 | -1.14731E-07 | -1.32031E-09 |
| 30 | -49.536 | -3.58778E-06 | -1.51652E-07 | -4.21497E-10 |
| 31 | -11.097 | -4.01806E-05 | 5.78536E-07 | -3.83048E-09 |
| 32 | -1.067 | -5.14012E-05 | 3.96589E-06 | 5.12675E-10 |
| 33 | -84.746 | -9.39725E-05 | 2.40683E-06 | 1.83664E-08 |
| 34 | -19.376 | 3.43366E-04 | 1.79039E-06 | -6.6909E-09 |
| 35 | -5.308 | 2.75881E-04 | 2.51333E-07 | 1.18669E-08 |
| 36 | -14.558 | -1.72642E-04 | 1.29748E-06 | -2.49913E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | TABLE-US-00073 or the text next to it |
| m | magnification |  | -3.54 |  | 0.014 | printed | TABLE-US-00073 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -63.28 | mm | 0.38 | printed | TABLE-US-00101 |
| f_element2 | focal length of element 2 in air |  | 69.53 | mm | 0.417 | printed | TABLE-US-00101 |
| f_element3 | focal length of element 3 in air |  | 36.72 | mm | 0.22 | printed | TABLE-US-00101 |
| f_element4 | focal length of element 4 in air |  | 25.98 | mm | 0.156 | printed | TABLE-US-00101 |
| f_element5 | focal length of element 5 in air |  | 44.35 | mm | 0.266 | printed | TABLE-US-00101 |
| f_element6 | focal length of element 6 in air |  | -101.97 | mm | 0.612 | printed | TABLE-US-00101 |
| f_element7 | focal length of element 7 in air |  | 32.96 | mm | 0.198 | printed | TABLE-US-00101 |
| f_element8 | focal length of element 8 in air |  | -25.57 | mm | 0.153 | printed | TABLE-US-00101 |
| f_element9 | focal length of element 9 in air |  | 22.34 | mm | 0.134 | printed | TABLE-US-00101 |
| f_element10 | focal length of element 10 in air |  | -22.63 | mm | 0.136 | printed | TABLE-US-00101 |
| f_element11 | focal length of element 11 in air |  | 64.58 | mm | 0.387 | printed | TABLE-US-00101 |
| f_element12 | focal length of element 12 in air |  | 29.63 | mm | 0.178 | printed | TABLE-US-00101 |
| f_element13 | focal length of element 13 in air |  | -16.59 | mm | 0.0995 | printed | TABLE-US-00101 |
| f_element14 | focal length of element 14 in air |  | 36.16 | mm | 0.217 | printed | TABLE-US-00101 |
| f_element15 | focal length of element 15 in air |  | 83.99 | mm | 0.504 | printed | TABLE-US-00101 |
| f_element16 | focal length of element 16 in air |  | 21.08 | mm | 0.126 | printed | TABLE-US-00101 |
| f_element17 | focal length of element 17 in air |  | -12.32 | mm | 0.0739 | printed | TABLE-US-00101 |
| f_element18 | focal length of element 18 in air |  | 26.62 | mm | 0.16 | printed | TABLE-US-00101 |
| f_element19 | focal length of element 19 in air |  | -9.39 | mm | 0.0563 | printed | TABLE-US-00101 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 30.57, 6.15 and 0.98
  micrometers.
- TABLE-US-00101 prints rounded values for this example: working distance 1.28 mm, object height 2.1
  mm, diameter of the stop 20.59 mm, greatest angle of a central ray at the image 23.15 degrees.
  This file gives 1.27, 2.09, 20.50 (filled by the rays at the printed numerical aperture) and 23.2.

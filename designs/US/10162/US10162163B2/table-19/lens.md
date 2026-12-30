# Reproduction lens for a close object, 12 elements, 12.21 mm, magnification 0.8, NA 0.18

- lens: US10162163B2/table-19
- source: US10162163B2
- example: TABLE-US-00019 in text.md
- type: reproduction lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.21
- numerical_aperture: 0.18
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 12 elements and 10 aspheric
surfaces. The focal length is 12.21 mm, the magnification -0.8 and the numerical aperture on the
side of the object 0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.0932 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.18.
- Field: object heights up to 6.15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.174 | 2.53 | 1.75520 / 27.51 | element 1 |
| 2 | 181.093 | 4.69 | air |  |
| 3 | 80.000 | 2.74 | 1.75520 / 27.51 | element 2 |
| 4 | -222.051 | 5.36 | air |  |
| 5 | -19.728 | 1.01 | 1.63980 / 34.46 | element 3 |
| 6 | 55.506 | 0.1 | air |  |
| 7 | 18.713 | 4.22 | 1.49700 / 81.61 | element 4 |
| 8 | -20.481 | 1.82 | air | asphere |
| 9 | 14.895 | 2.67 | 1.71700 / 47.92 | element 5 |
| 10 | -170.914 | 0.71 | 1.69895 / 30.13 | element 6 |
| 11 | 37.736 | 0.8 | air |  |
| 12 | infinity | 0.78 | air | stop |
| 13 | -32.704 | 0.7 | 1.68893 / 31.07 | element 7 |
| 14 | 10.611 | 0.1 | air | asphere |
| 15 | 9.944 | 7.91 | 1.49700 / 81.54 | element 8, asphere |
| 16 | -23.726 | 0.3 | air | asphere |
| 17 | infinity | 15 | 1.84666 / 23.78 | element 9 |
| 18 | infinity | 0.34 | air |  |
| 19 | 14.537 | 3.07 | 1.76182 / 26.52 | element 10, asphere |
| 20 | -22.336 | 0.43 | air | asphere |
| 21 | -39.900 | 0.76 | 1.53368 / 55.90 | element 11, asphere |
| 22 | 10.795 | 3.75 | air | asphere |
| 23 | -8.659 | 0.86 | 1.53368 / 55.90 | element 12, asphere |
| 24 | 34.534 | 1.04 | air | asphere |
| 25 | infinity | 0.3 | 1.51640 / 65.06 | filter or cover glass |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -2.501 | 3.96328E-07 | 0 | 0 |
| 14 | 0 | 7.37862E-05 | 0 | 0 |
| 15 | -0.579 | 9.90599E-05 | 0 | 0 |
| 16 | 0 | 6.45169E-05 | 0 | 0 |
| 19 | 0 | -1.65312E-07 | -3.31238E-08 | 0 |
| 20 | 0 | 6.33148E-08 | 1.47372E-06 | 0 |
| 21 | 0 | 2.52692E-08 | 1.69426E-06 | 2.53564E-08 |
| 22 | 0 | 9.53833E-09 | -7.46227E-07 | 1.01372E-07 |
| 23 | 0 | -1.69115E-03 | 9.17126E-05 | -1.39048E-06 |
| 24 | 0 | -1.71866E-03 | 6.91391E-05 | -8.66396E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.21 | mm | 0.0488 | printed | TABLE-US-00019 or the text next to it |
| m | magnification |  | -0.8 |  | 0.0047 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 40.2 | mm | 0.241 | printed | TABLE-US-00024 |
| f_element11 | focal length of element 11 in air |  | -15.8 | mm | 0.0948 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | -12.9 | mm | 0.0774 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 0.23, 0.5 and 0.03
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 30.1 mm, object height 6.1
  mm, diameter of the stop 9.8 mm, greatest angle of a central ray at the image 21.6 degrees. This
  file gives 30.09, 6.15, 9.82 (filled by the rays at the printed numerical aperture) and 21.8.

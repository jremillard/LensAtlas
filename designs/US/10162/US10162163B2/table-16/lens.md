# Reproduction lens for a close object, 13 elements, 11.7 mm, magnification 0.85, NA 0.21

- lens: US10162163B2/table-16
- source: US10162163B2
- example: TABLE-US-00016 in text.md
- type: reproduction lens
- elements: 13
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.7
- numerical_aperture: 0.21
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 13 elements and 14 aspheric
surfaces. The focal length is 11.7 mm, the magnification -0.85 and the numerical aperture on the
side of the object 0.21.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18.1165 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.21.
- Field: object heights up to 5.7882.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.000 | 4.44 | 1.78069 / 28.19 | element 1 |
| 2 | -16.891 | 2.71 | air | conic |
| 3 | -16.322 | 3.3 | 1.64216 / 38.89 | element 2, asphere |
| 4 | 22.199 | 2.69 | air | asphere |
| 5 | 24.152 | 4.5 | 1.49700 / 81.61 | element 3, asphere |
| 6 | -21.050 | 0.1 | air |  |
| 7 | 19.474 | 4.83 | 1.49700 / 81.61 | element 4 |
| 8 | -21.043 | 0.1 | air | asphere |
| 9 | 8.264 | 3.16 | 1.61770 / 60.46 | element 5 |
| 10 | 31.355 | 0.7 | 1.72047 / 34.71 | element 6 |
| 11 | 5.948 | 1.85 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | -18.538 | 0.7 | 1.72047 / 34.71 | element 7 |
| 14 | 8.011 | 1.71 | 1.61800 / 63.33 | element 8 |
| 15 | 19.989 | 0.79 | air |  |
| 16 | 14.320 | 3.99 | 1.49700 / 81.61 | element 9, asphere |
| 17 | -16.644 | 0.1 | air | asphere |
| 18 | 15.000 | 2.47 | 1.49700 / 81.61 | element 10, asphere |
| 19 | 19.201 | 3.2 | air | asphere |
| 20 | 12.099 | 3.93 | 1.63490 / 23.88 | element 11, asphere |
| 21 | -38.092 | 1.78 | air | asphere |
| 22 | -19.577 | 0.7 | 1.53368 / 55.90 | element 12, asphere |
| 23 | 105.748 | 1.78 | air | asphere |
| 24 | -11.682 | 1 | 1.53368 / 55.90 | element 13, asphere |
| 25 | 32.477 | 1.04 | air | asphere |
| 26 | infinity | 0.38 | 1.51640 / 65.06 | filter or cover glass |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1.232 | 0 |
| 3 | 0 | 3.85355E-06 |
| 4 | 0 | -5.02295E-06 |
| 5 | -3.224 | -2.82481E-05 |
| 8 | -1.801 | 7.66872E-07 |
| 16 | -0.579 | 1.13991E-06 |
| 17 | 0 | 2.37246E-06 |
| 18 | 0 | 1.24827E-05 |
| 19 | 0 | -8.252E-06 |
| 20 | -2.866 | 1.79188E-04 |
| 21 | 0 | 5.51534E-06 |
| 22 | 0 | 3.73931E-06 |
| 23 | 0 | -1.36482E-06 |
| 24 | 0 | 5.28357E-06 |
| 25 | 0 | -3.99482E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.7 | mm | 0.0468 | printed | TABLE-US-00016 or the text next to it |
| m | magnification |  | -0.85 |  | 0.0034 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.1 | mm | 0.121 | printed | TABLE-US-00024 |
| f_element12 | focal length of element 12 in air |  | -30.9 | mm | 0.185 | printed | TABLE-US-00024 |
| f_element13 | focal length of element 13 in air |  | -16 | mm | 0.096 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 2.46, 0.6 and 0.16
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 18.1 mm, object height 5.8
  mm, diameter of the stop 7.5 mm, greatest angle of a central ray at the image 21.9 degrees. This
  file gives 18.12, 5.79, 7.53 (filled by the rays at the printed numerical aperture) and 22.1.

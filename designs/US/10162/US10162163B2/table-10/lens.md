# Reproduction lens for a close object, 15 elements, 36.39 mm, magnification 0.4, NA 0.08

- lens: US10162163B2/table-10
- source: US10162163B2
- example: TABLE-US-00010 in text.md
- type: reproduction lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 36.39
- numerical_aperture: 0.08
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and image pickup
system". It images a close object directly onto a sensor. It has 15 elements and 10 aspheric
surfaces. The focal length is 36.39 mm, the magnification -0.4 and the numerical aperture on the
side of the object 0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22.0163 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.08.
- Field: object heights up to 25.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000.000 | 12.02 | 1.74400 / 44.78 | element 1 |
| 2 | -75.500 | 15.36 | air |  |
| 3 | 150.000 | 6.54 | 1.74400 / 44.78 | element 2 |
| 4 | -120.513 | 13.67 | air |  |
| 5 | 29.997 | 3.4 | 1.65844 / 50.88 | element 3 |
| 6 | 21.508 | 7.64 | air |  |
| 7 | -16.766 | 1.51 | 1.68893 / 31.08 | element 4, asphere |
| 8 | 23.675 | 4.33 | air | asphere |
| 9 | 78.561 | 4.88 | 1.49700 / 81.61 | element 5 |
| 10 | -17.774 | 0.31 | air |  |
| 11 | 144.084 | 4.14 | 1.84666 / 23.78 | element 6 |
| 12 | -20.335 | 2.18 | 1.72047 / 34.71 | element 7 |
| 13 | 48.592 | 1.09 | air |  |
| 14 | infinity | -0.54 | air | stop |
| 15 | 22.360 | 4.08 | 1.53366 / 55.96 | element 8, asphere |
| 16 | -51.095 | 0.3 | air | asphere |
| 17 | -91.654 | 1.5 | 1.72047 / 34.71 | element 9 |
| 18 | 16.117 | 5.91 | 1.61800 / 63.33 | element 10 |
| 19 | -27.784 | 0.1 | air |  |
| 20 | infinity | 21 | 1.84666 / 23.78 | element 11 |
| 21 | infinity | 0.1 | air |  |
| 22 | 22.867 | 5.99 | 1.49700 / 81.61 | element 12, asphere |
| 23 | -29.539 | 0.3 | air | asphere |
| 24 | 39.218 | 2.45 | 1.70154 / 41.24 | element 13 |
| 25 | 12.794 | 5.51 | air |  |
| 26 | -100.547 | 4.5 | 1.53366 / 55.96 | element 14, asphere |
| 27 | -15.000 | 1.73 | air | asphere |
| 28 | -13.523 | 1 | 1.53366 / 55.96 | element 15, asphere |
| 29 | 34.257 | 3 | air | asphere |
| 30 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 31 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -3.70912E-05 | 1.59394E-07 |
| 8 | -0.553 | -2.1794E-06 | 0 |
| 15 | 0 | 1.98953E-06 | 0 |
| 16 | 6.562 | 4.04195E-05 | 0 |
| 22 | 0 | 8.15542E-06 | 0 |
| 23 | 0 | 5.13863E-05 | 0 |
| 26 | 0 | -1.94239E-04 | 0 |
| 27 | 0 | -1.89042E-05 | 0 |
| 28 | 0 | 8.97798E-05 | 0 |
| 29 | 0 | -2.09862E-04 | 1.99502E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.39 | mm | 0.146 | printed | TABLE-US-00010 or the text next to it |
| m | magnification |  | -0.4 |  | 0.0016 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 94.8 | mm | 0.569 | printed | TABLE-US-00024 |
| f_element14 | focal length of element 14 in air |  | 32.4 | mm | 0.194 | printed | TABLE-US-00024 |
| f_element15 | focal length of element 15 in air |  | -18 | mm | 0.108 | printed | TABLE-US-00024 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The lens table does not give the distance of the object. It is calculated from the printed
  distance of the image, and the printed magnification follows from it. Rays from the middle of the
  object at 100, 70 and 40 percent of the aperture miss the image point by 1.64, 0.04 and 0.09
  micrometers.
- TABLE-US-00024 prints rounded values for this example: working distance 22 mm, object height 25.2
  mm, diameter of the stop 13.5 mm, greatest angle of a central ray at the image 17.4 degrees. This
  file gives 22.02, 25.25, 13.51 (filled by the rays at the printed numerical aperture) and 17.4.

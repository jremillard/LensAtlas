# Zoom lens, 12 elements, 6.41 to 122.84 mm, f/3.11 to 6.47

- lens: US8149515B2/example-3
- source: US8149515B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41 to 122.84
- f_number: 3.11 to 6.47
- half_field_deg: 31.2 to 1.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 6.41 to 122.84 mm at f/3.11
to 6.47, with a half field of 31.2 to 1.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41 | 3.11 | 31.2 | 0.62 | 26.5 | 15.43 | 4.91 | 2.57 |
| 2 | 16.54 | 3.86 | 13.2 | 10.95 | 12.02 | 6.19 | 7.55 | 9.16 |
| 3 | 122.84 | 6.47 | 1.81 | 27.64 | 0.75 | 1.3 | 19.22 | 2.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.849 | 1.23 | 1.84666 / 23.8 | element 1 |
| 2 | 35.896 | 7.12 | 1.497 / 81.5 | element 2 |
| 3 | -264.127 | 0.05 | air |  |
| 4 | 31.08 | 4.18 | 1.7725 / 49.6 | element 3 |
| 5 | 97.197 | d5 | air |  |
| 6 | 48.513 | 0.72 | 1.883 / 40.8 | element 4 |
| 7 | 10.385 | 4.13 | air |  |
| 8 | -20.09 | 0.56 | 1.7725 / 49.6 | element 5 |
| 9 | 19.881 | 0.01 | air |  |
| 10 | 13.218 | 2 | 2.14352 / 17.8 | element 6, asphere |
| 11 | 30 | d11 | air |  |
| 12 | infinity | 8.71 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | 7.947 | 3.29 | 1.58913 / 61.1 | element 7, asphere |
| 15 | -48.57 | 0.05 | air |  |
| 16 | 71.006 | 0.72 | 1.7495 / 35.3 | element 8 |
| 17 | 9.442 | 1.99 | air |  |
| 18 | infinity | 3.61 | air | stop |
| 19 | 10.385 | 3.7 | 1.4565 / 90.3 | element 9, asphere |
| 20 | -67.109 | 5.94 | air |  |
| 21 | -7.573 | 0.55 | 1.58913 / 61.1 | element 10 |
| 22 | -48.018 | d22 | air |  |
| 23 | 24.19 | 4.2 | 1.6935 / 53.2 | element 11, asphere |
| 24 | -12.383 | 0.61 | 1.84666 / 23.8 | element 12 |
| 25 | -20.531 | d25 | air |  |
| 26 | infinity | 0.32 | 1.54427 / 70.6 |  |
| 27 | infinity | 0.51 | 1.494 / 75 |  |
| 28 | infinity | 0.41 | air |  |
| 29 | infinity | 0.51 | 1.49831 / 65.1 |  |
| 30 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.760271 | -2.14965E-05 | -8.27907E-08 | -1.85857E-09 | 2.38955E-11 |
| 14 | -0.381331 | -6.18891E-05 | -6.15089E-07 | -1.05099E-08 | 0 |
| 19 | -0.353354 | -4.79216E-05 | 2.24978E-08 | 1.0387E-08 | 7.88194E-11 |
| 23 | -1.63549 | -1.48372E-05 | -3.23057E-08 | 6.95691E-09 | -1.44518E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.11 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.54 | mm | 0.0662 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.11 | mm | 0.00827 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 122.84 | mm | 0.491 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.11 | mm | 0.0614 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

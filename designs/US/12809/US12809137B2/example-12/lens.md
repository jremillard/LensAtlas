# Zoom lens, 12 elements, 12.36 to 28.42 mm, f/4.12 to 6.76

- lens: US12809137B2/example-12
- source: US12809137B2
- example: Example 12, TABLE-US-00034 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 28.42
- f_number: 4.12 to 6.76
- half_field_deg: 53.8 to 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 7 aspheric surfaces. The focal length is 12.36 to 28.42
mm at f/4.12 to 6.76, with a half field of 53.8 to 27.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.12 | 53.8 | 19.01 | 1.29 | 4.89 | 18.16 |
| 2 | 17.48 | 5.02 | 41.2 | 10.52 | 2.14 | 10.34 | 19.09 |
| 3 | 28.42 | 6.76 | 27.3 | 1.55 | 3.45 | 14.96 | 28.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.2744 | 0.9998 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5181 | 4.7818 | air |  |
| 3 | 67.4008 | 1.3431 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 10.1077 | 5.4298 | air | asphere |
| 5 | 24.959 | 2.9265 | 1.66121 / 20.35 | element 3, asphere |
| 6 | 29.5738 | d6 | air | asphere |
| 7 | 33.432 | 1.4759 | 1.53409 / 55.87 | element 4, asphere |
| 8 | -36.7163 | 11.4232 | air | asphere |
| 9 | infinity | 0.78 | air | stop |
| 10 | 23.124 | 1.6283 | 1.43875 / 94.66 | element 5 |
| 11 | -95.0148 | 0.1 | air |  |
| 12 | 15.556 | 3.5092 | 1.43875 / 94.66 | element 6 |
| 13 | -7.9835 | 0.6146 | 1.883 / 39.22 | element 7 |
| 14 | 23.8173 | 3.2011 | 1.64769 / 33.79 | element 8 |
| 15 | -9.5009 | 0.0498 | air |  |
| 16 | 101.0289 | 0.6098 | 1.52841 / 76.45 | element 9 |
| 17 | 19.6123 | 1.7449 | 1.60342 / 38.03 | element 10 |
| 18 | -50.9593 | d18 | air | asphere |
| 19 | -46.3738 | 0.4641 | 2.001 / 29.14 | element 11 |
| 20 | 14.9109 | d20 | air |  |
| 21 | -20.3593 | 2.181 | 1.48749 / 70.24 | element 12 |
| 22 | -12.5785 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.3832725E-05 | -1.6016039E-07 | 2.3350858E-09 | 0 |
| 4 | 0 | -3.4777524E-05 | 2.0864297E-07 | -1.3147514E-08 | 1.2037335E-10 |
| 5 | 0 | -2.9653522E-04 | -7.7688148E-07 | -6.4926116E-09 | 1.0794603E-10 |
| 6 | 0 | -3.0391279E-04 | -4.9976964E-07 | 1.0218913E-08 | -2.2298397E-11 |
| 7 | 0 | -3.6669886E-05 | 3.2617785E-07 | -6.2280553E-09 | 4.1526666E-10 |
| 8 | 0 | -3.2797319E-05 | 5.0050357E-07 | -1.2096583E-08 | 4.5940436E-10 |
| 18 | 0 | 1.3752563E-04 | 3.5325374E-07 | -2.0783381E-08 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00034 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.16 | mm | 0.0726 | printed | TABLE-US-00034 or the text next to it |
| f_2 | focal length | position 2 | 17.48 | mm | 0.0699 | printed | TABLE-US-00034 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.09 | mm | 0.0764 | printed | TABLE-US-00034 or the text next to it |
| f_3 | focal length | position 3 | 28.42 | mm | 0.114 | printed | TABLE-US-00034 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.35 | mm | 0.113 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

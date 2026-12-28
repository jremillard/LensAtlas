# Zoom lens, 10 elements, 12.86 to 24.05 mm, f/5.15 to 6.64

- lens: US12809137B2/example-10
- source: US12809137B2
- example: Example 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.86 to 24.05
- f_number: 5.15 to 6.64
- half_field_deg: 52.6 to 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 8 aspheric surfaces. The focal length is 12.86 to 24.05
mm at f/5.15 to 6.64, with a half field of 52.6 to 29.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 12.86 | 5.15 | 52.6 | 21.7 | 3.58 | 4.9 | 18.88 |
| 2 | 18.19 | 6 | 38.4 | 10.32 | 5.49 | 11.76 | 14.61 |
| 3 | 24.05 | 6.64 | 29.3 | 1.27 | 9.03 | 10.94 | 14.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.6204 | 0.9999 | 1.48749 / 70.24 | element 1 |
| 2 | 12.5001 | 4.6865 | air |  |
| 3 | 29.3939 | 1.177 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 9.92 | 8.0358 | air | asphere |
| 5 | -26.4469 | 3.4807 | 1.66121 / 20.35 | element 3, asphere |
| 6 | -29.2948 | d6 | air | asphere |
| 7 | -110.5349 | 1.6024 | 1.53409 / 55.87 | element 4, asphere |
| 8 | -16.5423 | 8.7802 | air | asphere |
| 9 | infinity | 1.336 | air | stop |
| 10 | 11.6956 | 3.2887 | 1.43875 / 94.66 | element 5 |
| 11 | -6.6643 | 0.4944 | 1.883 / 39.22 | element 6 |
| 12 | 19.7261 | 2.8563 | 1.62004 / 36.26 | element 7 |
| 13 | -7.8036 | 1.6138 | air |  |
| 14 | 37.7165 | 0.7502 | 1.43875 / 94.66 | element 8, asphere |
| 15 | 55.8885 | d15 | air | asphere |
| 16 | 74.2464 | 0.4959 | 1.8515 / 40.78 | element 9 |
| 17 | 14.4958 | d17 | air |  |
| 18 | -28.6513 | 1.4378 | 1.48749 / 70.24 | element 10 |
| 19 | -23.6233 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.0921846E-05 | 4.3327815E-07 | -1.0017594E-08 | 4.4859494E-11 |
| 4 | 0 | 1.3240384E-05 | 5.552452E-07 | -1.4917513E-08 | -1.2182318E-10 |
| 5 | 0 | -1.3351261E-04 | -9.6003628E-07 | -3.1246901E-09 | 1.0283004E-10 |
| 6 | 0 | -1.2424635E-04 | -4.5058342E-07 | 4.6203345E-09 | 1.050572E-11 |
| 7 | 0 | -2.57773E-04 | -2.6113718E-06 | -2.5110334E-08 | -3.700471E-09 |
| 8 | 0 | -2.1547724E-04 | -1.6646947E-06 | -6.2767732E-08 | -1.9842423E-09 |
| 14 | 0 | 2.2894507E-05 | -2.427152E-06 | -1.1525576E-07 | 1.2049261E-08 |
| 15 | 0 | 2.0034505E-04 | -2.8651768E-06 | -1.1327398E-07 | 1.2568097E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.86 | mm | 0.0514 | printed | TABLE-US-00028 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.88 | mm | 0.0755 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 18.19 | mm | 0.0728 | printed | TABLE-US-00028 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.61 | mm | 0.0584 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 24.05 | mm | 0.0962 | printed | TABLE-US-00028 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.29 | mm | 0.0572 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

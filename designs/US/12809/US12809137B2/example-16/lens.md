# Zoom lens, 11 elements, 12.28 to 23.83 mm, f/4.64 to 6.24

- lens: US12809137B2/example-16
- source: US12809137B2
- example: Example 16, TABLE-US-00046 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.28 to 23.83
- f_number: 4.64 to 6.24
- half_field_deg: 54.3 to 30
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 11 elements and 7 aspheric surfaces. The focal length is 12.28 to 23.83
mm at f/4.64 to 6.24, with a half field of 54.3 to 30 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.28 | 4.64 | 54.3 | 19.52 | 8.63 | 1.29 | 6.36 | 14.97 |
| 2 | 17.37 | 5.33 | 39.6 | 8.1 | 8.98 | 2.58 | 3.56 | 19.85 |
| 3 | 23.83 | 6.24 | 30 | 0.83 | 7.09 | 4.66 | 8.27 | 17.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.9316 | 1.0001 | 1.48749 / 70.24 | element 1 |
| 2 | 12.4999 | 3.3191 | air |  |
| 3 | 29.6661 | 1.0554 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 9.7183 | 7.5555 | air | asphere |
| 5 | -51.1177 | 2.749 | 1.66121 / 20.35 | element 3, asphere |
| 6 | -39.0384 | d6 | air | asphere |
| 7 | -210.6221 | 2.0002 | 1.53409 / 55.87 | element 4, asphere |
| 8 | -16.4519 | d8 | air | asphere |
| 9 | infinity | 0.05 | air | stop |
| 10 | 9.0618 | 3.76 | 1.43875 / 94.66 | element 5 |
| 11 | -9.8676 | 0.6251 | 1.95375 / 32.32 | element 6 |
| 12 | 16.2074 | 0.0502 | air |  |
| 13 | 14.357 | 3.2006 | 1.71736 / 29.52 | element 7 |
| 14 | -10.6426 | 0.8317 | air |  |
| 15 | 881.5853 | 2.5099 | 1.497 / 81.54 | element 8 |
| 16 | -8.74 | 0.5001 | 1.804 / 46.53 | element 9 |
| 17 | -22.8093 | d17 | air | asphere |
| 18 | -32.0621 | 0.4426 | 1.77535 / 50.31 | element 10 |
| 19 | 15.0724 | d19 | air |  |
| 20 | 78.1026 | 1.7502 | 1.48749 / 70.24 | element 11 |
| 21 | -46.5828 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.6777015E-04 | -2.2957206E-06 | 1.3277977E-08 | 0 |
| 4 | 0 | 1.1992882E-04 | -2.1330736E-06 | -3.1526966E-08 | 2.8343686E-10 |
| 5 | 0 | -9.360249E-05 | -1.6179738E-06 | -1.2503161E-08 | 1.7378989E-10 |
| 6 | 0 | -9.6608503E-05 | -1.4574428E-06 | 8.406237E-09 | 2.5478204E-13 |
| 7 | 0 | -1.8431456E-04 | -2.9637152E-06 | 4.266633E-08 | -2.2698593E-09 |
| 8 | 0 | -1.4402061E-04 | -3.2736086E-06 | 9.7442379E-08 | -3.1564561E-09 |
| 17 | 0 | 1.7152636E-04 | 1.765074E-06 | 3.1550724E-08 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.28 | mm | 0.0491 | printed | TABLE-US-00046 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.97 | mm | 0.0599 | printed | TABLE-US-00046 or the text next to it |
| f_2 | focal length | position 2 | 17.37 | mm | 0.0695 | printed | TABLE-US-00046 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.85 | mm | 0.0794 | printed | TABLE-US-00046 or the text next to it |
| f_3 | focal length | position 3 | 23.83 | mm | 0.0953 | printed | TABLE-US-00046 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.98 | mm | 0.0719 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

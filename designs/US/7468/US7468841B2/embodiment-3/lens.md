# Zoom lens, 8 elements, 5.45 to 20.71 mm, f/2.9 to 4.88

- lens: US7468841B2/embodiment-3
- source: US7468841B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.45 to 20.71
- f_number: 2.9 to 4.88
- half_field_deg: 34.35 to 9.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 8
elements and 3 aspheric surfaces. The focal length is 5.45 to 20.71 mm at f/2.9 to 4.88, with a half
field of 34.35 to 9.78 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.45 | 2.9 | 34.35 | 27.966 | 2.201 | 2.589 |
| 2 | 10.38 | 3.56 | 19.16 | 10.81 | 2.736 | 7.216 |
| 3 | 20.71 | 4.88 | 9.78 | 1.195 | 4.157 | 15.548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.895 | 1 | 1.8061 / 40.7 | element 1 |
| 2 | 8.722 | 4.205 | air | asphere |
| 3 | 19.151 | 1.254 | 1.7433 / 49.2 | element 2 |
| 4 | 9.31 | 2.5 | 1.84666 / 23.8 | element 3 |
| 5 | 17.568 | d5 | air |  |
| 6 | 14.767 | 2.5 | 1.7433 / 49.2 | element 4 |
| 7 | -16.3 | 0.45 | 1.84666 / 23.8 | element 5 |
| 8 | -67.902 | 1 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 6.84 | 1.353 | 1.58913 / 61.3 | element 6, asphere |
| 11 | 23.683 | d11 | air |  |
| 12 | 16.592 | 0.5 | 1.90366 / 29.5 | element 7 |
| 13 | 5.281 | 5.46 | air |  |
| 14 | 8.626 | 2.242 | 1.48749 / 70.4 | element 8, asphere |
| 15 | -149.678 | d15 | air |  |
| 16 | infinity | 2.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.7 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.16136E-04 | -1.4239E-06 | 9.10122E-09 | -4.3752E-10 |
| 10 | 0 | -1.30241E-04 | -1.80468E-06 | -1.23733E-07 | 2.71888E-09 |
| 14 | 0 | -1.83379E-04 | -1.79509E-06 | 9.80836E-08 | -3.67018E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.45 | mm | 0.0218 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.38 | mm | 0.0415 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 20.71 | mm | 0.0828 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

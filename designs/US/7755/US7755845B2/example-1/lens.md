# Zoom lens, 11 elements, 3.41 to 134.48 mm, f/1.65 to 5.13

- lens: US7755845B2/example-1
- source: US7755845B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.41 to 134.48
- f_number: 1.65 to 5.13
- half_field_deg: 33.45 to 0.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 3.41 to 134.48 mm at f/1.65
to 5.13, with a half field of 33.45 to 0.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.41 | 1.65 | 33.45 | 0.52 | 30.5 | 9.06 | 9.94 | 1.176367 |
| 2 | 34.67 | 2.24 | 3.71 | 23.56 | 7.46 | 3.3 | 15.7 | 1.178115 |
| 3 | 134.48 | 5.13 | 0.96 | 29.32 | 1.7 | 17.61 | 1.38 | 1.171405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.207 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.142 | 5.45 | 1.48749 / 70.2 | element 2 |
| 3 | -325.945 | 0.17 | air |  |
| 4 | 43.541 | 3.4 | 1.48749 / 70.2 | element 3 |
| 5 | 298.33 | 0.17 | air |  |
| 6 | 26.891 | 3.25 | 1.60311 / 60.6 | element 4 |
| 7 | 65.488 | d7 | air |  |
| 8 | 50.09 | 0.7 | 2.0006 / 25.5 | element 5 |
| 9 | 5.971 | 3.51 | air |  |
| 10 | -17.285 | 0.6 | 1.58313 / 59.4 | element 6 |
| 11 | 7.69 | 2.8 | 1.92286 / 18.9 | element 7 |
| 12 | 43.001 | d12 | air |  |
| 13 | infinity | 1.3 | air | stop |
| 14 | 22.573 | 2.7 | 1.58313 / 59.4 | element 8, asphere |
| 15 | 215.489 | d15 | air | asphere |
| 16 | 15.337 | 2.7 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -53.052 | 0.33 | air | asphere |
| 18 | 123.556 | 0.6 | 1.84666 / 23.8 | element 10 |
| 19 | 11.628 | 3.6 | 1.51742 / 52.4 | element 11 |
| 20 | -15.274 | d20 | air |  |
| 21 | infinity | 0.3 | 1.514 / 70 |  |
| 22 | infinity | 1.51 | air |  |
| 23 | infinity | 0.8 | 1.544 / 60 |  |
| 24 | infinity | 0.6 | air |  |
| 25 | infinity | 0.75 | 1.49 / 70 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.07355 | -8.726E-05 | 0 | 0 | 0 |
| 15 | 722.6 | -6.549E-05 | 4.12E-07 | 0 | 0 |
| 16 | -1.294 | -4.795E-05 | 1.775E-07 | 2.179E-09 | -3.479E-11 |
| 17 | -34.32 | 3.512E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.45 | mm | 0.0578 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 34.67 | mm | 0.139 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.31 | mm | 0.0812 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 134.48 | mm | 0.538 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.87 | mm | 0.0672 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `bf_2` is printed as 20.31 and calculates to 20.21. In the two other
  positions the back focus is the space d20 plus 4.51 and 4.49; d20 is 15.70 here, which gives
  20.21. So 20.31 is most likely a misprint. The printed number is kept.

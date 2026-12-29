# Zoom lens, 6 elements, 39.33 to 67.55 mm, f/4.66 to 8

- lens: US5459616A/example-7
- source: US5459616A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.66 to 8
- half_field_deg: 28.77 to 17.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.33 to 67.55 mm at f/4.66 to 8, with a half
field of 28.77 to 17.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.66 | 28.775 | 12.198 | 9.443603 |
| 2 | 51.54 | 6.1 | 22.775 | 6.982 | 22.633692 |
| 3 | 67.55 | 8 | 17.73 | 3 | 39.928033 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2398 | 2.0118 | 1.6968 / 56.49 | element 1 |
| 2 | 33.3467 | 1.3845 | air |  |
| 3 | -27.3753 | 1.2 | 1.834 / 37.16 | element 2 |
| 4 | 72.584 | 3.6613 | air |  |
| 5 | 17.0396 | 3.7994 | 1.56873 / 63.16 | element 3 |
| 6 | -21.7216 | 0.2 | air |  |
| 7 | -32.149 | 1.8845 | 1.49241 / 57.66 | element 4 |
| 8 | -36.1417 | 0.8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -29.3331 | 2.5 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -24.4821 | 5.7268 | air |  |
| 12 | -8.6836 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -16.4555 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 6.9871 | 1.2369E-04 | 2.5643E-07 | -1.2788E-08 | 7.0669E-10 |
| 10 | 0.8131 | 1.1014E-04 | 3.8033E-07 | 1.8852E-08 | -1.1932E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.44 | mm | 0.0378 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.64 | mm | 0.0906 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.93 | mm | 0.16 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

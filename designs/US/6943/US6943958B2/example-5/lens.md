# Zoom lens, 11 elements, 11.03 to 21.4 mm, f/2.84 to 3.54

- lens: US6943958B2/example-5
- source: US6943958B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.03 to 21.4
- f_number: 2.84 to 3.54
- half_field_deg: 45.3 to 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and camera using the same". It
has 11 elements and 3 aspheric surfaces. The focal length is 11.03 to 21.4 mm at f/2.84 to 3.54,
with a half field of 45.3 to 27.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 11.03 | 2.84 | 45.3 | 25.00349 | 29.39721 | 0.053719 |
| 2 | 16 | 3.16 | 34.85 | 9.69634 | 38.08129 | 0.054277 |
| 3 | 21.4 | 3.54 | 27.5 | 1.12206 | 47.54647 | 0.026831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.9626 | 1.8 | 1.788 / 47.37 | element 1 |
| 2 | 15.4644 | 5.7694 | air |  |
| 3 | 24.0647 | 1.8 | 1.8061 / 40.73 | element 2 |
| 4 | 11.4 | 6.4527 | air | asphere |
| 5 | 93.8265 | 5.3657 | 1.80518 / 25.42 | element 3 |
| 6 | -70.6964 | 2.3869 | air |  |
| 7 | -40.2675 | 1 | 1.8042 / 46.5 | element 4 |
| 8 | 44.729 | 2.6883 | air |  |
| 9 | 35.467 | 3 | 1.69895 / 30.13 | element 5 |
| 10 | -338.3015 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 28.7903 | 3.5478 | 1.7433 / 49.33 | element 6, asphere |
| 13 | -37.5026 | 3.5016 | air |  |
| 14 | -27.9954 | 3.8932 | 1.804 / 46.57 | element 7 |
| 15 | 11.7093 | 5.55 | 1.48749 / 70.23 | element 8 |
| 16 | -153.6895 | 0.1534 | air |  |
| 17 | 19.293 | 7.3037 | 1.57135 / 52.95 | element 9 |
| 18 | -18.9398 | 0.1 | air |  |
| 19 | -43.5264 | 0.9 | 1.8061 / 40.73 | element 10, asphere |
| 20 | 14.1195 | 7.4898 | 1.48749 / 70.23 | element 11 |
| 21 | -19.0456 | d21 | air |  |
| 22 | infinity | 4.8 | 1.54 / 63 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.6654 | -1.1724E-05 | -4.9913E-08 | -1.5401E-10 | -2.0568E-12 |
| 12 | -1.0297 | -5.4696E-06 | 8.8924E-09 | -7.514E-10 | 4.6863E-12 |
| 19 | 13.9303 | -2.0674E-06 | 1.1292E-07 | 6.2119E-10 | -2.9356E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.03 | mm | 0.0441 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21.4 | mm | 0.0856 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text before the table calls this lens the sixth example, the table and the drawings say 5.

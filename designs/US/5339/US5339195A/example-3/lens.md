# Zoom lens, 7 elements, 36 to 68 mm, f/4.8 to 7

- lens: US5339195A/example-3
- source: US5339195A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.8 to 7
- half_field_deg: 30.96 to 17.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two unit zoom lens system". It has 7
elements and 1 aspheric surface. The focal length is 36 to 68 mm at f/4.8 to 7, with a half field of
30.96 to 17.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 36 | 4.8 | 30.96 | 22.21 | 25.89 |
| 2 | 49.5 | 5.73 | 23.57 | 11.658 | 33.49 |
| 3 | 68 | 7 | 17.62 | 4.002 | 43.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.215 | 1.5 | 1.7725 / 49.66 | element 1 |
| 2 | 18.335 | 4.79 | air |  |
| 3 | 20.279 | 2.9 | 1.80518 / 25.43 | element 2 |
| 4 | 29.135 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 11.875 | 4.34 | 1.48749 / 70.2 | element 3, asphere |
| 7 | -38.031 | 1.66 | air |  |
| 8 | -22.139 | 1.2 | 1.80518 / 25.43 | element 4 |
| 9 | 60.406 | 2.11 | 1.56732 / 42.83 | element 5 |
| 10 | -28.074 | 3.54 | air |  |
| 11 | -236.409 | 2.44 | 1.84666 / 23.78 | element 6 |
| 12 | -37.409 | 7.63 | air |  |
| 13 | -8.833 | 1.5 | 1.72916 / 54.68 | element 7 |
| 14 | -18.662 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.6867E-05 | 2.2551E-08 | -5.9906E-09 | 4.8085E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.89 | mm | 0.216 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.49 | mm | 0.297 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.9 | mm | 0.408 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of element 4 is missing in the text. The Abbe number of 25.43 is that of the glass with
  1.80518 in the same table, and with it all printed focal lengths and back focuses follow.
- The table was read by an AI from the text of the patent and traced before it was taken.

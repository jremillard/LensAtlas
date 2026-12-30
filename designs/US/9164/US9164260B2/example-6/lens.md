# Wide-angle camera lens, 10.31 mm, f/4.08

- lens: US9164260B2/example-6
- source: US9164260B2
- example: Example 6, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.31 to None
- f_number: 4.08 to None
- half_field_deg: 64.81 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon for a camera with a mirror: the image lies far behind the last lens. Two
aspheric surfaces; one is a thin plastic layer on glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d7 | d20 |
|---|---|---|---|---|---|---|
| 1 | infinity | 10.31 | 4.08 | 64.81 | 6.16247 | 3.49999 |
| 2 | 388.4553 | not given | not given | not given | 6.68545 | 2.97701 |
| 3 | 79.0918 | not given | not given | not given | 8.23679 | 1.42568 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.6436 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 24.5842 | 6.3 | air |  |
| 3 | 28.6538 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.8573 | 15.5214 | air | asphere |
| 5 | 217.7922 | 2 | 1.497820 / 82.56 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 59.3823 | d7 | air | asphere |
| 8 | 102.2117 | 8 | 1.717360 / 29.52 | element 5 |
| 9 | -18.6489 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.7037 | 10.7268 | 1.620040 / 36.30 | element 7 |
| 11 | -41.1871 | 0.8 | air |  |
| 12 | 219.6123 | 2.5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.3986 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 287.5191 | 0.1 | air |  |
| 15 | 26.0643 | 4.2519 | 1.517420 / 52.32 | element 10 |
| 16 | -15.0566 | 0.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 104.6963 | 2.5 | 1.516800 / 64.12 | element 11 |
| 19 | -11.1953 | 0.8 | 1.772500 / 49.61 | element 12 |
| 20 | 151.7174 | d20 | air |  |
| 21 | 363.5607 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -19.934 | 0.1 | air |  |
| 23 | -83.9202 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 22.4295 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -23.3833 | 0.1 | air |  |
| 26 | 97.1263 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -14.9813 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | 38.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8207 | -6.8027E-06 | 4.5449E-08 | -8.5083E-11 | -2.0811E-13 | -9.979E-17 | 3.8069E-19 | -1.6124E-20 | -2.1704E-23 |
| 7 | -12.5408 | 2.5293E-05 | -4.6502E-08 | 2.2859E-11 | 5.7636E-13 | 2.2293E-15 | -2.2264E-17 | -1.3358E-20 | 4.4629E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.31 | mm | 0.0412 | printed | table 6 |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.1 | mm | 0.152 | printed | table 6 |
| bf_2 | paraxial image distance from the last surface | position 2 | 38.1 | mm | 0.152 | printed | table 6 |
| bf_3 | paraxial image distance from the last surface | position 3 | 38.1 | mm | 0.152 | printed | table 6 |
| m_2 | magnification | position 2 | -0.025 |  | 0.0001 | printed | table 6 |
| m_3 | magnification | position 3 | -0.1 |  | 0.0004 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

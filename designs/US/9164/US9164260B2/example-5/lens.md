# Wide-angle camera lens, 10.3 mm, f/4.17

- lens: US9164260B2/example-5
- source: US9164260B2
- example: Example 5, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.3 to None
- f_number: 4.17 to None
- half_field_deg: 64.84 to None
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
| 1 | infinity | 10.3 | 4.17 | 64.84 | 6.16247 | 3.5 |
| 2 | 388.9734 | not given | not given | not given | 6.52867 | 3.13381 |
| 3 | 79.9564 | not given | not given | not given | 7.61717 | 2.04531 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.3831 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 23.2938 | 6.3 | air |  |
| 3 | 27.5491 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.7702 | 14.2885 | air | asphere |
| 5 | 273.4999 | 2 | 1.755000 / 52.29 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 55.6948 | d7 | air | asphere |
| 8 | 49.183 | 7 | 1.672700 / 32.11 | element 5 |
| 9 | -16.1713 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.7963 | 10.7268 | 1.620040 / 36.30 | element 7 |
| 11 | -36.6819 | 0.1 | air |  |
| 12 | 533.9192 | 5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.9681 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 233.8827 | 0.1 | air |  |
| 15 | 26.0608 | 4 | 1.517420 / 52.32 | element 10 |
| 16 | -15.6077 | 1 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 103.7491 | 3.8 | 1.516800 / 64.12 | element 11 |
| 19 | -11.1953 | 1 | 1.772500 / 49.61 | element 12 |
| 20 | 171.1107 | d20 | air |  |
| 21 | 204.9527 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -20.293 | 0.1 | air |  |
| 23 | -82.6214 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 22.2173 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -24.279 | 0.1 | air |  |
| 26 | 84.6349 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -15.1083 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | 38.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8253 | -5.4021E-06 | 3.0914E-08 | -1.3659E-10 | -3.3477E-13 | -3.7424E-16 | -1.9508E-19 | -1.7694E-20 | -2.1704E-23 |
| 7 | -14.1668 | 2.72E-05 | -5.9615E-08 | -2.5132E-11 | 4.7394E-13 | 2.0073E-15 | -1.8435E-17 | 6.055E-21 | 3.7962E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | table 5 |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.1 | mm | 0.152 | printed | table 5 |
| bf_2 | paraxial image distance from the last surface | position 2 | 38.1 | mm | 0.152 | printed | table 5 |
| bf_3 | paraxial image distance from the last surface | position 3 | 38.1 | mm | 0.152 | printed | table 5 |
| m_2 | magnification | position 2 | -0.025 |  | 0.0001 | printed | table 5 |
| m_3 | magnification | position 3 | -0.1 |  | 0.0004 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- Examples 2 and 9 of the patent (tables 2 and 9) are the same lens. Example 2 gives no focusing,
  example 9 moves the groups in another way to focus on near objects.
- The table was read by an AI from the text of the patent and traced before it was taken.

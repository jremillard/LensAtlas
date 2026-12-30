# Wide-angle camera lens, 10.3 mm, f/4.05

- lens: US9164260B2/example-4
- source: US9164260B2
- example: Example 4, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.3 to None
- f_number: 4.05 to None
- half_field_deg: 64.82 to None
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
| 1 | infinity | 10.3 | 4.05 | 64.82 | 6.16247 | 3.5 |
| 2 | 388.3787 | not given | not given | not given | 6.67277 | 2.9897 |
| 3 | 79.2347 | not given | not given | not given | 8.18564 | 1.47683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.7401 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 25.2008 | 6.3 | air |  |
| 3 | 29.6192 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.8609 | 15.85 | air | asphere |
| 5 | 268.5786 | 2 | 1.497820 / 82.56 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 60.1438 | d7 | air | asphere |
| 8 | 68.2903 | 8 | 1.717360 / 29.52 | element 5 |
| 9 | -19.2174 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.3868 | 10.7 | 1.620040 / 36.30 | element 7 |
| 11 | -41.7857 | 0.8 | air |  |
| 12 | 544.7219 | 2.5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.6804 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 222.2112 | 0.1 | air |  |
| 15 | 27.5945 | 4.45 | 1.518230 / 58.89 | element 10 |
| 16 | -14.8195 | 0.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 103.3517 | 2.5 | 1.518230 / 58.89 | element 11 |
| 19 | -11.1953 | 0.8 | 1.772500 / 49.61 | element 12 |
| 20 | 158.8896 | d20 | air |  |
| 21 | 294.6507 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -19.8308 | 0.1 | air |  |
| 23 | -77.6423 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 23.331 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -23.1555 | 0.1 | air |  |
| 26 | 105.9939 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -15.3452 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | 38.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8298 | -6.1026E-06 | 4.1154E-08 | -7.6098E-11 | -1.6003E-13 | 3.8466E-17 | 7.0126E-19 | -1.4581E-20 | -2.1704E-23 |
| 7 | -9.2417 | 2.3089E-05 | -5.0174E-08 | 4.6891E-11 | 6.3674E-13 | 1.9663E-15 | -2.3616E-17 | -2.7489E-20 | 4.7622E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | table 4 |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.1 | mm | 0.152 | printed | table 4 |
| bf_2 | paraxial image distance from the last surface | position 2 | 38.1 | mm | 0.152 | printed | table 4 |
| bf_3 | paraxial image distance from the last surface | position 3 | 38.1 | mm | 0.152 | printed | table 4 |
| m_2 | magnification | position 2 | -0.025 |  | 0.0001 | printed | table 4 |
| m_3 | magnification | position 3 | -0.1 |  | 0.0004 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

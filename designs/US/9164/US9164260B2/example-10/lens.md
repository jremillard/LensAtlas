# Wide-angle camera lens, 10.3 mm, f/4.12

- lens: US9164260B2/example-10
- source: US9164260B2
- example: Example 10, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10.3 to None
- f_number: 4.12 to None
- half_field_deg: 64.9 to None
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

| position | object distance | focal length | F-number | half field (deg) | d7 | d20 | bf |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 10.3 | 4.12 | 64.9 | 6.16246 | 3.5 | 38.09954 |
| 2 | 390.2937 | not given | not given | not given | 6.42633 | 3.1042 | 38.23147 |
| 3 | 81.2892 | not given | not given | not given | 7.20786 | 1.93191 | 38.62224 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.7672 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 24.577 | 6.3 | air |  |
| 3 | 28.7072 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.8772 | 15.4198 | air | asphere |
| 5 | 227.4516 | 2 | 1.497820 / 82.56 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 60.5653 | d7 | air | asphere |
| 8 | 100.2184 | 10.5567 | 1.717360 / 29.52 | element 5 |
| 9 | -18.3051 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.8841 | 10.7268 | 1.620040 / 36.30 | element 7 |
| 11 | -40.9234 | 0.8 | air |  |
| 12 | 209.2887 | 2.5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.4796 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 293.3894 | 0.1 | air |  |
| 15 | 26.0919 | 3.9432 | 1.517420 / 52.32 | element 10 |
| 16 | -15.0216 | 0.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 102.8124 | 2.5 | 1.516800 / 64.12 | element 11 |
| 19 | -11.1953 | 0.8 | 1.772500 / 49.61 | element 12 |
| 20 | 151.9214 | d20 | air |  |
| 21 | 360.5447 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -20.1968 | 0.1 | air |  |
| 23 | -82.8925 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 22.522 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -23.9026 | 0.1 | air |  |
| 26 | 99.3551 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -15.0235 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | bf | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8194 | -6.6675E-06 | 4.7125E-08 | -8.1275E-11 | -2.0084E-13 | -8.6484E-17 | 4.0631E-19 | -1.609E-20 | -2.1704E-23 |
| 7 | -14.5207 | 2.6308E-05 | -4.1914E-08 | 3.0013E-11 | 5.9101E-13 | 2.3634E-15 | -2.2355E-17 | -1.7331E-20 | 4.0068E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | table 10 |
| bf_1 | paraxial image distance from the last surface | position 1 | 38.09954 | mm | 0.152 | printed | table 10 |
| bf_2 | paraxial image distance from the last surface | position 2 | 38.23147 | mm | 0.153 | printed | table 10 |
| bf_3 | paraxial image distance from the last surface | position 3 | 38.62224 | mm | 0.154 | printed | table 10 |
| m_2 | magnification | position 2 | -0.025 |  | 0.0001 | printed | table 10 |
| m_3 | magnification | position 3 | -0.1 |  | 0.0004 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wide-angle camera lens, 10.3 mm, f/4.08

- lens: US9164260B2/example-3
- source: US9164260B2
- example: Example 3, in text.md
- type: camera lens, wide-angle
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 4.08
- half_field_deg: 64.85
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

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0887 | 4 | 1.816000 / 46.63 | element 1 |
| 2 | 25.2008 | 6.3 | air |  |
| 3 | 29.6192 | 3.5 | 1.729030 / 54.04 | element 2 |
| 4 | 9.856 | 15.8448 | air | asphere |
| 5 | 236.1722 | 2 | 1.497820 / 82.56 | element 3 |
| 6 | 40 | 0.5 | 1.553890 / 38.09 | element 4 |
| 7 | 60.5981 | 6.1625 | air | asphere |
| 8 | 86.9847 | 8 | 1.717360 / 29.52 | element 5 |
| 9 | -19.2982 | 1.5 | 1.816000 / 46.63 | element 6 |
| 10 | 9.612 | 10.7268 | 1.620040 / 36.30 | element 7 |
| 11 | -41.293 | 0.8 | air |  |
| 12 | 283.9959 | 2.5 | 1.516800 / 64.12 | element 8 |
| 13 | -10.5331 | 1 | 1.755000 / 52.29 | element 9 |
| 14 | 256.1395 | 0.1 | air |  |
| 15 | 26.846 | 4.4394 | 1.517420 / 52.32 | element 10 |
| 16 | -14.9478 | 0.5 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 102.3075 | 2.5 | 1.516800 / 64.12 | element 11 |
| 19 | -11.1953 | 0.8 | 1.772500 / 49.61 | element 12 |
| 20 | 155.7889 | 3.5 | air |  |
| 21 | 324.2212 | 3 | 1.516800 / 64.12 | element 13 |
| 22 | -19.9279 | 0.1 | air |  |
| 23 | -80.8508 | 1 | 1.834810 / 42.72 | element 14 |
| 24 | 22.9204 | 5.5 | 1.497820 / 82.52 | element 15 |
| 25 | -23.397 | 0.1 | air |  |
| 26 | 103.6067 | 7.5 | 1.497820 / 82.52 | element 16 |
| 27 | -15.1862 | 1 | 1.772500 / 49.61 | element 17 |
| 28 | -38.2138 | 38.0981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.8238 | -6.3577E-06 | 4.4469E-08 | -7.7356E-11 | -1.7466E-13 | -2.1396E-18 | 6.2903E-19 | -1.5122E-20 | -2.1704E-23 |
| 7 | -11.5548 | 2.4361E-05 | -4.6118E-08 | 3.691E-11 | 6.0195E-13 | 1.9444E-15 | -2.3879E-17 | -2.2081E-20 | 4.8172E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.0412 | printed | table 3 |
| bf | paraxial image distance from the last surface |  | 38.0981 | mm | 0.152 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints kappa, which is 1 for a sphere. The table has K = kappa - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

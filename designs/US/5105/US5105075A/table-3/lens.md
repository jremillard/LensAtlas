# Lithography lens for 248.4 nm, 5 times smaller

- lens: US5105075A/table-3
- source: US5105075A
- example: Table 3, FIG. 4, in text.md
- type: lithography, lenses
- elements: 12
- surfaces: sphere
- materials: fused silica
- configurations: 1
- object: finite
- magnification: 0.2
- object_field_mm: 100
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Canon, from the patent
"Projection exposure apparatus". All parts are lenses, there is no mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 100 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Aperture: not given in the text.
- Field: image heights up to 10.
- Image: surface 25, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.62115 | 15 | 1.52113 | patent surface 1 |
| 2 | -3002.34716 | 198.58486 | air | patent surface 2 |
| 3 | 447.09682 | 8 | 1.52113 | patent surface 3 |
| 4 | 120.41202 | 6.85 | air | patent surface 4 |
| 5 | 1361.15326 | 8 | 1.52113 | patent surface 5 |
| 6 | 116.03892 | 60 | air | patent surface 6 |
| 7 | 233.10252 | 24 | 1.52113 | patent surface 7 |
| 8 | -194.78245 | 1 | air | patent surface 8 |
| 9 | 183.54325 | 20 | 1.52113 | patent surface 9 |
| 10 | -539.4599 | 30 | air | patent surface 10 |
| 11 | 68.35126 | 27 | 1.52113 | patent surface 11 |
| 12 | 49.48403 | 55 | air | patent surface 12 |
| 13 | -74.3818 | 12 | 1.52113 | patent surface 13 |
| 14 | 121.20157 | 30 | air | patent surface 14 |
| 15 | -36.94984 | 20 | 1.52113 | patent surface 15 |
| 16 | -53.05412 | 1 | air | patent surface 16 |
| 17 | -664.38932 | 18 | 1.52113 | patent surface 17 |
| 18 | -89.10035 | 1 | air | patent surface 18 |
| 19 | 358.30545 | 16.5 | 1.52113 | patent surface 19 |
| 20 | -215.2059 | 1 | air | patent surface 20 |
| 21 | 122.34875 | 18.5 | 1.52113 | patent surface 21 |
| 22 | 608.00265 | 1 | air | patent surface 22 |
| 23 | 68.11099 | 20 | 1.52113 | patent surface 23 |
| 24 | 103.07287 | 73.1419 | air | patent surface 24 |
| 25 | infinity |  |  | image |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 73.1419 | mm | 0.01 | printed | S_2 in the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With NA 0.3 the light on the axis meets within 0.03 waves, and the image lies at the printed
  distance to four decimals. So the whole table is right.
- Magnification: not printed. The table gives exactly 0.2000.
- Aperture: the patent gives no number. NA 0.3 was only used for the test of the table.
- Field: the patent speaks of points 10 mm from the axis on the wafer.
- The first lens stands alone near the mask. It is moved to correct the size of the picture, and so
  is the distance to the mask.
- The table was read by an AI from the text of the patent and traced before it was taken.

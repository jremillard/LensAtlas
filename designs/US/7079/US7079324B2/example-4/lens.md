# Zoom projection lens, 23.5 to 31.6 mm

- lens: US7079324B2/example-4
- source: US7079324B2
- example: Table 7, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for projectors with liquid crystal panels, with plastic aspheres. The table runs
from the screen to the panel. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d8 | d11 | d13 | d20 | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 2100 | 15.5294 | 30.14 | 1.8594 | 7.6954 | 0.9 | 1.85 |
| 2 | 2100 | 10.6048 | 15.8585 | 11.6223 | 1.4507 | 16.5878 | 2.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.30264 | 2.4 | 1.84666 / 23.8 |  |
| 2 | 29.06773 | 4.5021 | air |  |
| 3 | 57.58216 | 2.2 | 1.52996 / 55.8 | asphere |
| 4 | 28.1121 | 6.7695 | air | asphere |
| 5 | -55.43384 | 2.2 | 1.48749 / 70.2 |  |
| 6 | 65.18485 | d6 | air |  |
| 7 | 99.88649 | 5.4242 | 1.83400 / 37.2 |  |
| 8 | -78.02861 | d8 | air |  |
| 9 | 48.02402 | 4.2979 | 1.83400 / 37.2 |  |
| 10 | 159.69401 | 22.671 | air |  |
| 11 | infinity | d11 | air | aperture stop |
| 12 | -36.77684 | 1.5 | 1.75520 / 27.5 |  |
| 13 | -205.53931 | d13 | air |  |
| 14 | -123.70149 | 1.5 | 1.83400 / 37.2 |  |
| 15 | 27.93362 | 5.7 | 1.60311 / 60.7 |  |
| 16 | -236.54179 | 0.15 | air |  |
| 17 | 53.57628 | 10.074 | 1.48749 / 70.2 |  |
| 18 | -31.5691 | 0.15 | air |  |
| 19 | -299.47998 | 4.1373 | 1.52996 / 55.8 | asphere |
| 20 | -78.88286 | d20 | air | asphere |
| 21 | 91.59604 | 4.5 | 1.48749 / 70.2 |  |
| 22 | -221.5602 | 1.45 | air |  |
| 23 | infinity | 55 | 1.84666 / 23.8 |  |
| 24 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 8.5949 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 8.29005 | -1.53525E-05 | 1.99375E-08 | -1.17593E-10 | 3.26386E-13 | -8.32741E-16 |
| 4 | -1.97476 | -5.03956E-06 | 7.92029E-09 | 5.34636E-11 | -3.42798E-13 | 4.21247E-16 |
| 19 | 36.85349 | -1.97384E-05 | -3.50105E-08 | 7.16275E-11 | -3.50947E-13 | 6.96058E-16 |
| 20 | -1.0498 | -1.58375E-05 | -2.47872E-08 | 3.79764E-11 | -1.56452E-13 | 3.253E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.5 | mm | 0.094 | printed | table header |
| f_2 | focal length | position 2 | 31.6 | mm | 0.094 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for a far object, the printed distance of the screen is 2.1 m. The
  image of the near screen lies 0.05 to 0.11 mm behind the printed panel distance, equally in both
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

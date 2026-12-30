# Zoom projection lens, 20.4 to 39.7 mm

- lens: US7079324B2/example-3
- source: US7079324B2
- example: Table 5, in text.md
- type: zoom projection lens
- elements: 14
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
- Stop: surface 12.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d9 | d12 | d14 | d21 | F-number |
|---|---|---|---|---|---|---|---|
| 1 | 2100 | 17.5669 | 38.4099 | 1.875 | 7.9412 | 0.9 | 1.85 |
| 2 | 2100 | 1.6 | 0.6 | 21.54 | 0.9875 | 41.9655 | 3.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.57786 | 2.2 | 1.84666 / 23.8 |  |
| 2 | 19.26381 | 6.985 | air |  |
| 3 | 68.68298 | 3.2 | 1.52996 / 55.8 | asphere |
| 4 | 31.402 | 10.0059 | air | asphere |
| 5 | -23.06703 | 2 | 1.48749 / 70.2 |  |
| 6 | -142.42449 | 4.5 | 1.69895 / 30.1 |  |
| 7 | -42.55434 | d7 | air |  |
| 8 | 125.67028 | 4.7452 | 1.83400 / 37.2 |  |
| 9 | -100.0108 | d9 | air |  |
| 10 | 49.52234 | 4.4514 | 1.58267 / 46.4 |  |
| 11 | 445.16477 | 19.4041 | air |  |
| 12 | infinity | d12 | air | aperture stop |
| 13 | -38.68609 | 1.5 | 1.75520 / 27.5 |  |
| 14 | -209.17028 | d14 | air |  |
| 15 | -521.00866 | 1.5 | 1.83400 / 37.2 |  |
| 16 | 30.28309 | 5.7 | 1.48749 / 70.2 |  |
| 17 | -159.49708 | 0.15 | air |  |
| 18 | 54.58126 | 8.4148 | 1.48749 / 70.2 |  |
| 19 | -36.95692 | 0.15 | air |  |
| 20 | -111.70304 | 4.2005 | 1.52996 / 55.8 | asphere |
| 21 | -55.88571 | d21 | air | asphere |
| 22 | 113.61568 | 4.2 | 1.48749 / 70.2 |  |
| 23 | -158.14288 | 1.45 | air |  |
| 24 | infinity | 55 | 1.84666 / 23.8 |  |
| 25 | infinity | 3.8 | 1.51633 / 64.1 |  |
| 26 | infinity | 8.6125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 9.28254 | 2.69498E-06 | 1.66465E-08 | -9.32548E-11 | 4.42842E-13 | -7.57029E-16 |
| 4 | -4.03516 | 6.46512E-06 | -3.77153E-09 | -1.85042E-10 | 9.50324E-13 | -2.21519E-15 |
| 20 | -27.97288 | -1.59632E-05 | -1.6179E-08 | 5.12399E-11 | -1.85141E-13 | -3.94901E-16 |
| 21 | -5.91335 | -1.44712E-05 | -1.18896E-08 | 3.18141E-11 | -1.05013E-13 | 2.27861E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.4 | mm | 0.0816 | printed | table header |
| f_2 | focal length | position 2 | 39.7 | mm | 0.0816 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are for a far object, the printed distance of the screen is 2.1 m. The
  image of the near screen lies 0.05 to 0.11 mm behind the printed panel distance, equally in both
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

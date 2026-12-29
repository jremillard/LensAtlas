# Lithography lens for 435.8 nm, 10 times smaller

- lens: US5105075A/table-1
- source: US5105075A
- example: Table 1, FIG. 2, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.1
- object_field_mm: 200
- wavelength_um: 0.4358
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Canon, from the patent
"Projection exposure apparatus". All parts are lenses, there is no mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 435.8 nm, the wavelength of the laser, as printed.

## System

- Object at a distance of 259.819 from surface 1.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Aperture: not given in the text.
- Field: image heights up to 10.
- Image: surface 32, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.86 | 9.975 | 1.50415 | patent surface 1 |
| 2 | -81.46 | 3.429 | 1.6025 | patent surface 2 |
| 3 | 51.49 | 14.028 | air | patent surface 3 |
| 4 | 540.12 | 4.987 | 1.6025 | patent surface 4 |
| 5 | 62.56 | 41.773 | air | patent surface 5 |
| 6 | -68.02 | 9.664 | 1.56226 | patent surface 6 |
| 7 | -74.29 | 4.052 | air | patent surface 7 |
| 8 | 1355.17 | 15.587 | 1.50415 | patent surface 8 |
| 9 | -73.55 | 10.287 | air | patent surface 9 |
| 10 | 135.96 | 10.599 | 1.53639 | patent surface 10 |
| 11 | -200.04 | 13.093 | air | patent surface 11 |
| 12 | 81.78 | 9.352 | 1.56226 | patent surface 12 |
| 13 | 160.24 | 24.004 | air | patent surface 13 |
| 14 | -463.01 | 9.664 | 1.53639 | patent surface 14 |
| 15 | -146.45 | 2.805 | 1.6025 | patent surface 15 |
| 16 | 64.24 | 34.915 | air | patent surface 16 |
| 17 | 49.49 | 8.417 | 1.62753 | patent surface 17 |
| 18 | 30.04 | 11.222 | air | patent surface 18 |
| 19 | -16.99 | 2.493 | 1.6025 | patent surface 19 |
| 20 | 351.55 | 11.534 | 1.50415 | patent surface 20 |
| 21 | -22.57 | 1.247 | air | patent surface 21 |
| 22 | -654.15 | 9.975 | 1.50415 | patent surface 22 |
| 23 | -74.32 | 4.751 | air | patent surface 23 |
| 24 | 153.24 | 11.534 | 1.53639 | patent surface 24 |
| 25 | -275.84 | 8.728 | air | patent surface 25 |
| 26 | 50.46 | 7.17 | 1.56226 | patent surface 26 |
| 27 | 144.7 | 10.911 | air | patent surface 27 |
| 28 | 41.1 | 7.17 | 1.56226 | patent surface 28 |
| 29 | -387.53 | 11.222 | air | patent surface 29 |
| 30 | -95.33 | 3.117 | 1.62753 | patent surface 30 |
| 31 | -291.36 | 12.54469 | air | patent surface 31 |
| 32 | infinity |  |  | image |

The number in the material column is the index at 435.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| shift_s1 | change of an image height of 10 mm, if the mask moves by 1 mm | paraxial change of the magnification | 26 | um | 1 | printed | Table 2, S_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 28: the text of the patent has no number for the distance D_28, the thickness of a lens.
  With 7.17 mm, the thickness of the lens before it, the magnification is 0.1000. That is the
  reduction of the first steppers of Canon, so 7.17 is used here. It is a calculated number, not a
  printed one.
- With this value the light on the axis meets within 0.1 waves at NA 0.3, so the guess is good.
- Wavelength: the patent describes this lens with a light source for the g line, 435.8 nm. The
  indices fit that. It does not say so in the table.
- Magnification: not printed, calculated from the table.
- Image distance: not printed.
- Aperture: the patent gives no number. NA 0.3 was only used for the test of the table.
- Field: the patent speaks of points 10 mm from the axis on the wafer.
- Table 2 says that an image height of 10 mm changes by 26 µm if the mask moves by 1 mm. The table
  with 7.17 mm gives 26.5 µm.
- The table was read by an AI from the text of the patent and traced before it was taken.

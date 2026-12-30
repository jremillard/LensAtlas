# Overhead projector lens, 4 single lenses, 234.68 mm

- lens: US4867555A/table-3
- source: US4867555A
- example: Table 3
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 234.68
- magnification: -9.5 to -2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for an overhead projector that magnifies the sheet 2.5 to 9.5 times when the whole head moves
up and down. The long space inside holds the turning mirror. The last lens is negative, which keeps
the lens above the sheet short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | bf |
|---|---|---|
| 1 | 304.6 | 2331.24 |
| 2 | 319 | 1508.88 |
| 3 | 373.8 | 686.2156 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.87 | 3 | 1.5111 / 60.41 | element 1 |
| 2 | -152.35 | 1 | air |  |
| 3 | 89.286 | 14 | 1.5168 / 64.17 | element 2 |
| 4 | -2221.31 | 93 | air |  |
| 5 | 211.68 | 14 | 1.6259 / 35.70 | element 3 |
| 6 | -503.85 | 10 | air |  |
| 7 | -96.154 | 3 | 1.5168 / 64.17 | element 4 |
| 8 | 1292.47 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 234.68 | mm | 0.93872 | printed | text after table 3 |
| f_lens_1 | focal length of lens 1 (surfaces 1 to 2) |  | -632.69 | mm | 2.53076 | printed | text after table 3 |
| f_lens_2 | focal length of lens 2 (surfaces 3 to 4) |  | 166.43 | mm | 0.66572 | printed | text after table 3 |
| f_lens_3 | focal length of lens 3 (surfaces 5 to 6) |  | 239.96 | mm | 0.95984 | printed | text after table 3 |
| f_lens_4 | focal length of lens 4 (surfaces 7 to 8) |  | -173.05 | mm | 0.6922 | printed | text after table 3 |
| magnification_1 | magnification | position 1 | -9.5 |  | 0.038 | printed | table 4 |
| magnification_2 | magnification | position 2 | -6 |  | 0.024 | printed | table 4 |
| magnification_3 | magnification | position 3 | -2.5 |  | 0.01 | printed | table 4 |
| image_1 | distance from the last surface to the image | position 1 | 2330 | mm | 6 | printed | table 4, projection distance |
| image_2 | distance from the last surface to the image | position 2 | 1510 | mm | 4 | printed | table 4, projection distance |
| image_3 | distance from the last surface to the image | position 3 | 686 | mm | 4 | printed | table 4, projection distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The "back focal distance" of the patent is the distance from the sheet to surface 1.
- Field: a sheet of A4 size.
- The radius of surface 3 is missing in table 3. It is taken from the claims, which print this table
  again: 89.286.
- The table was read by an AI from the text of the patent and traced before it was taken.

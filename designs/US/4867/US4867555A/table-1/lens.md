# Overhead projector lens, 4 single lenses, 244.96 mm

- lens: US4867555A/table-1
- source: US4867555A
- example: Table 1
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 244.96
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
| 1 | 305.3 | 2437.921 |
| 2 | 320.3 | 1583.302 |
| 3 | 377.5 | 725.104 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -113.37 | 5 | 1.5111 / 60.41 | element 1 |
| 2 | -170.5 | 1 | air |  |
| 3 | 90.018 | 14 | 1.5168 / 64.17 | element 2 |
| 4 | 3264.7 | 92.56 | air |  |
| 5 | 248.9 | 12 | 1.6200 / 36.37 | element 3 |
| 6 | -274.58 | 10 | air |  |
| 7 | -96.024 | 5 | 1.5168 / 64.17 | element 4 |
| 8 | 900 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 244.96 | mm | 0.97984 | printed | text after table 1 |
| f_lens_1 | focal length of lens 1 (surfaces 1 to 2) |  | -673.96 | mm | 10.1094 | printed | text after table 1 |
| f_lens_2 | focal length of lens 2 (surfaces 3 to 4) |  | 178.85 | mm | 0.7154 | printed | text after table 1 |
| f_lens_3 | focal length of lens 3 (surfaces 5 to 6) |  | 212.44 | mm | 0.84976 | printed | text after table 1 |
| f_lens_4 | focal length of lens 4 (surfaces 7 to 8) |  | -167.61 | mm | 0.67044 | printed | text after table 1 |
| magnification_1 | magnification | position 1 | -9.5 |  | 0.038 | printed | table 2 |
| magnification_2 | magnification | position 2 | -6 |  | 0.024 | printed | table 2 |
| magnification_3 | magnification | position 3 | -2.5 |  | 0.01 | printed | table 2 |
| image_1 | distance from the last surface to the image | position 1 | 2440 | mm | 6 | printed | table 2, projection distance |
| image_2 | distance from the last surface to the image | position 2 | 1580 | mm | 4 | printed | table 2, projection distance |
| image_3 | distance from the last surface to the image | position 3 | 725 | mm | 4 | printed | table 2, projection distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The "back focal distance" of the patent is the distance from the sheet to surface 1.
- Field: a sheet of A4 size.
- The printed focal length of lens 1, -673.96 mm, does not fit its radii, which give -682.2 mm. The
  whole lens and the other three lenses fit within 0.02 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom projection lens for a picture chip, 25.8 to 30 mm, F/2.8

- lens: US6844984B2/table-2
- source: US6844984B2
- example: Table 2 with Table 5, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 2.8
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens for projectors with a chip of tiny mirrors or a liquid crystal picture, by Zeiss
Jena. The front group (negative) and the middle group (positive) move, the last lens stands still
near the picture. No aspheric surfaces. The table runs from the screen to the picture chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Field: image heights up to 13.8.
- Image plane at the printed distance, the last thickness.

| position | d6 | d14 |
|---|---|---|
| 1 | 5.89 | 18.21 |
| 2 | 2.55 | 21.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.43 | 1.8 | 1.67341 / 46.8 |  |
| 2 | 14.75 | 4.14 | air |  |
| 3 | 18.97 | 2.94 | 1.69413 / 31.1 |  |
| 4 | 41.57 | 1.8 | air |  |
| 5 | -76.63 | 1.6 | 1.52458 / 59.2 |  |
| 6 | 76.63 | d6 | air |  |
| 7 | 17.15 | 3.41 | 1.83935 / 37.0 |  |
| 8 | 39.81 | 2.8 | 1.73430 / 28.2 |  |
| 9 | 11.97 | 1.17 | air |  |
| 10 | 24.76 | 2.64 | 1.77621 / 49.4 |  |
| 11 | -79.72 | 0.2 | air |  |
| 12 | 14.23 | 4.6 | 1.80832 / 46.3 |  |
| 13 | -17.4 | 1.2 | 1.65222 / 33.6 |  |
| 14 | 10.37 | d14 | air |  |
| 15 | 35.48 | 8.1 | 1.67341 / 46.8 |  |
| 16 | -347.16 | 6 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.06 | printed | below Table 2 |
| f_2 | focal length | position 2 | 30 | mm | 0.06 | printed | below Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance to the picture chip from Table 5. It is printed for one
  position only. For a screen at infinity the focus is about 0.2 to 0.8 mm closer; a screen a few
  meters away moves it outward.
- The F-number is printed for the lens as a whole ("max. aperture ratio").
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom projection lens for a picture chip, 19.2 to 22.3 mm, F/2.6

- lens: US6844984B2/table-3
- source: US6844984B2
- example: Table 3 with Table 5, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 2.6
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
- F-number 2.6 (focal length divided by entrance pupil diameter).
- Field: image heights up to 10.9.
- Image plane at the printed distance, the last thickness.

| position | d6 | d13 |
|---|---|---|
| 1 | 5.4 | 14 |
| 2 | 2.96 | 16.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.8 | 3 | 1.67402 / 39.0 |  |
| 2 | 11.87 | 4.93 | air |  |
| 3 | 16.3 | 2.5 | 1.72310 / 29.3 |  |
| 4 | 34.64 | 1.3 | air |  |
| 5 | -112.67 | 2.6 | 1.61520 / 58.5 |  |
| 6 | 40.07 | d6 | air |  |
| 7 | 12.65 | 3.74 | 1.81264 / 25.2 |  |
| 8 | 9.47 | 0.95 | air |  |
| 9 | 19.32 | 2.43 | 1.75844 / 52.1 |  |
| 10 | -40.6 | 0.1 | air |  |
| 11 | 11.88 | 4.23 | 1.79012 / 44.0 |  |
| 12 | -9.94 | 1.28 | 1.67765 / 31.8 |  |
| 13 | 8.28 | d13 | air |  |
| 14 | 29.4 | 6.3 | 1.67340 / 46.9 |  |
| 15 | -108.14 | 4.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.2 | mm | 0.06 | printed | below Table 3 |
| f_2 | focal length | position 2 | 22.3 | mm | 0.06 | printed | below Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance to the picture chip from Table 5. It is printed for one
  position only. For a screen at infinity the focus is about 0.2 to 0.8 mm closer; a screen a few
  meters away moves it outward.
- The F-number is printed for the lens as a whole ("max. aperture ratio").
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f_1` (calculated 19.2653): the difference is 0.3 %. The other focal length
  agrees, so the table is taken as printed.

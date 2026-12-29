# Zoom projection lens for a picture chip, 19.2 to 22.3 mm, F/2.6

- lens: US6844984B2/table-1
- source: US6844984B2
- example: Table 1 with Table 5, in text.md
- type: zoom projection lens
- elements: 9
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

| position | d6 | d14 |
|---|---|---|
| 1 | 4.65 | 14.01 |
| 2 | 2.12 | 16.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.1 | 1.5 | 1.70557 / 41.0 |  |
| 2 | 12.68 | 5.81 | air |  |
| 3 | 17.7 | 2.76 | 1.79192 / 25.5 |  |
| 4 | 29.64 | 1.62 | air |  |
| 5 | -114.59 | 2.02 | 1.59143 / 60.9 |  |
| 6 | 48.35 | d6 | air |  |
| 7 | 13.63 | 2.8 | 1.80642 / 34.7 |  |
| 8 | 36.78 | 2.09 | 1.73429 / 28.2 |  |
| 9 | 9.86 | 1.08 | air |  |
| 10 | 21.13 | 2.41 | 1.80811 / 46.3 |  |
| 11 | -56.23 | 0.11 | air |  |
| 12 | 11.55 | 3.9 | 1.80811 / 46.3 |  |
| 13 | -13.63 | 1.18 | 1.67765 / 31.8 |  |
| 14 | 8.29 | d14 | air |  |
| 15 | 28.18 | 7.17 | 1.67340 / 46.9 |  |
| 16 | -113.02 | 4.3 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.2 | mm | 0.06 | printed | below Table 1 |
| f_2 | focal length | position 2 | 22.3 | mm | 0.06 | printed | below Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance to the picture chip from Table 5. It is printed for one
  position only. For a screen at infinity the focus is about 0.2 to 0.8 mm closer; a screen a few
  meters away moves it outward.
- The F-number is printed for the lens as a whole ("max. aperture ratio").
- The table was read by an AI from the text of the patent and traced before it was taken.

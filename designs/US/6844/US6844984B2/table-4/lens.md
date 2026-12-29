# Zoom projection lens for a picture chip, 25.8 to 30 mm, F/2.8

- lens: US6844984B2/table-4
- source: US6844984B2
- example: Table 4 with Table 5, in text.md
- type: zoom projection lens
- elements: 8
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

| position | d6 | d13 |
|---|---|---|
| 1 | 5.95 | 18.19 |
| 2 | 2.57 | 21.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.11 | 1.7 | 1.67402 / 39.0 |  |
| 2 | 15.05 | 4.59 | air |  |
| 3 | 19.17 | 2.8 | 1.65222 / 33.6 |  |
| 4 | 56.56 | 1.75 | air |  |
| 5 | -89.83 | 1.54 | 1.48914 / 70.2 |  |
| 6 | 45.05 | d6 | air |  |
| 7 | 16.13 | 6.46 | 1.70824 / 39.1 |  |
| 8 | 11.93 | 1.4 | air |  |
| 9 | 21.84 | 2.6 | 1.80832 / 46.3 |  |
| 10 | -79.02 | 0.1 | air |  |
| 11 | 13.81 | 4.24 | 1.80832 / 46.3 |  |
| 12 | -17.01 | 1.3 | 1.71142 / 30.0 |  |
| 13 | 10.1 | d13 | air |  |
| 14 | 35.42 | 7.9 | 1.67341 / 46.8 |  |
| 15 | -348.47 | 6.1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.06 | printed | below Table 4 |
| f_2 | focal length | position 2 | 30 | mm | 0.06 | printed | below Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance to the picture chip from Table 5. It is printed for one
  position only. For a screen at infinity the focus is about 0.2 to 0.8 mm closer; a screen a few
  meters away moves it outward.
- The F-number is printed for the lens as a whole ("max. aperture ratio").
- The table was read by an AI from the text of the patent and traced before it was taken.

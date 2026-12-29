# Projection lens for a cathode ray tube, 100 mm F/1.4, example 1

- lens: US4776682A/example-1
- source: US4776682A
- example: Numeric example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 24
- wavelength_um: 0.546
- reading: AI

## Description

A fast lens that throws the picture of a television tube on a screen, by Canon. Two air gaps change
with the distance of the screen, so that the picture stays sharp to the corners. The patent gives
the dimensions for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d4 | d8 |
|---|---|---|---|---|
| 1 | -0.058824 | 1818.814 | 7.44 | 12.48 |
| 2 | -0.045455 | 2330.762 | 6.61 | 12.19 |
| 3 | -0.025 | 4156.567 | 6.03 | 10.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.04 | 7.84 | 1.66152/50.9 |  |
| 2 | 278.87 | 0.32 | air |  |
| 3 | 89.44 | 9.71 | 1.60548/60.7 |  |
| 4 | 1026.64 | d4 | air |  |
| 5 | -202.69 | 3.45 | 1.69417/31.1 |  |
| 6 | 51.35 | 25.75 | air |  |
| 7 | 92.65 | 22.77 | 1.60548/60.7 |  |
| 8 | -177.09 | d8 | air |  |
| 9 | 119.31 | 23.64 | 1.51825/64.1 |  |
| 10 | -112.02 | 30.66 | air |  |
| 11 | -47.37 | 4.19 | 1.73429/28.5 |  |
| 12 | infinity | 6.62 | air |  |
| 13 | infinity | 12.7 | 1.54212/59.5 |  |
| 14 | infinity | 0 | air | phosphor, face plate of the tube in front |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | table header |
| magnification_1 | magnification | position 1 | -0.058824 |  | 0.000235 | printed | table |
| magnification_2 | magnification | position 2 | -0.045455 |  | 0.000182 | printed | table |
| magnification_3 | magnification | position 3 | -0.025 |  | 0.0001 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints the magnification 1/12 for the first position. The text says 1/17 in
  the list of figures, and with 1/17 the picture is as sharp as in the other positions (0.4 mm
  behind the tube face, 2.8 mm with 1/12). So 1/17 is used.
- Object distances: calculated from the magnifications of the table, the patent does not print them.
- The light is traced from the screen to the tube, as the table is printed. A magnification of 1/22
  means that the picture on the screen is 22 times larger.
- The best focus is up to 0.5 mm behind the last surface for light near the axis (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.

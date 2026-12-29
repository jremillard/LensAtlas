# Projection lens for a cathode ray tube, 100 mm F/1.4, example 2

- lens: US4776682A/example-2
- source: US4776682A
- example: Numeric example 2, in text.md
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
| 1 | -0.058824 | 1844.745 | 7.5 | 12.96 |
| 2 | -0.045455 | 2357.665 | 6.98 | 12.73 |
| 3 | -0.025 | 4237.87 | 6.57 | 10.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.69 | 6.08 | 1.66152/50.9 |  |
| 2 | -491.75 | 0.33 | air |  |
| 3 | 64.97 | 11.5 | 1.60548/60.7 |  |
| 4 | 244.23 | d4 | air |  |
| 5 | -432.99 | 3.49 | 1.69417/31.1 |  |
| 6 | 66.21 | 37.15 | air |  |
| 7 | 88.81 | 23.8 | 1.60548/60.7 |  |
| 8 | -175.8 | d8 | air |  |
| 9 | 122.6 | 14.28 | 1.51825/64.1 |  |
| 10 | 528.7 | 29.82 | air |  |
| 11 | -51.01 | 4.24 | 1.73429/28.5 |  |
| 12 | infinity | 0.72 | air |  |
| 13 | infinity | 10 | 1.54212/59.5 |  |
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

- Object distances: calculated from the magnifications of the table, the patent does not print them.
- The light is traced from the screen to the tube, as the table is printed. A magnification of 1/22
  means that the picture on the screen is 22 times larger.
- The best focus is up to 0.5 mm behind the last surface for light near the axis (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.

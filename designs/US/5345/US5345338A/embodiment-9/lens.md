# Zoom lens of a copying machine, 194 to 220 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-9
- source: US5345338A
- example: Embodiment 9, tables 17 and 18 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 194 to 220
- f_number: 9.0
- magnification: -0.5 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that makes copies between half and double size, by Minolta. The distance from the page
to the picture stays the same. The whole lens moves and its groups shift a little. Earlier zooms for
this need many more lenses. From the patent "Zoom lens system for use in a copying apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number 9 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d2 | d7 | d9 |
|---|---|---|---|---|---|
| 1 | -0.5 | 589.031 | 5.01 | 19.4 | 233.21 |
| 2 | -0.707 | 511.75 | 4.24 | 6.54 | 324.12 |
| 3 | -1 | 433.519 | 4 | 2.5 | 406.63 |
| 4 | -1.414 | 360.853 | 3.85 | 7.39 | 474.56 |
| 5 | -2 | 297.378 | 3.38 | 23.05 | 522.84 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.71 | 11 | 1.7170 / 47.9 |  |
| 2 | 147.33 | d2 | air |  |
| 3 | -280 | 2.5 | 1.6398 / 34.6 |  |
| 4 | 43.23 | 7 | air |  |
| 5 | infinity | 8.65 | air | stop |
| 6 | 105.5 | 6.5 | 1.6968 / 56.5 |  |
| 7 | -113.29 | d7 | air |  |
| 8 | 280 | 3.5 | 1.5168 / 64.2 |  |
| 9 | 88.03 | d9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 194 | mm | 0.78 | printed | head of the table |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | head of the table |
| f_5 | focal length | position 5 | 194 | mm | 0.78 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.0 mm, which proves the table. 885.8 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

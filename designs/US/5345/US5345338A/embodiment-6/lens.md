# Zoom lens of a copying machine, 185.6 to 210 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-6
- source: US5345338A
- example: Embodiment 6, tables 11 and 12 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 185.6 to 210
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

| position | magnification | object distance | d2 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | 559.453 | 4.76 | 7.61 | 12.63 | 229.45 |
| 2 | -0.707 | 487.805 | 4.18 | 6.84 | 3.8 | 311.28 |
| 3 | -1 | 413.977 | 4 | 6.6 | 1 | 388.32 |
| 4 | -1.414 | 343.834 | 4 | 6.81 | 4.21 | 455.05 |
| 5 | -2 | 281.023 | 4 | 7.45 | 14.34 | 507.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.49 | 9 | 1.7650 / 46.3 |  |
| 2 | 175.56 | d2 | air |  |
| 3 | -301.82 | 3.4 | 1.6545 / 33.9 |  |
| 4 | 40.6 | 9.4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 89.22 | 6 | 1.6700 / 57.1 |  |
| 7 | -110.95 | d7 | air |  |
| 8 | 242.54 | 3 | 1.5168 / 64.2 |  |
| 9 | 72.17 | d9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185.6 | mm | 0.74 | printed | head of the table |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 185.6 | mm | 0.74 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.1 mm, which proves the table. 844.7 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens of a copying machine, 185.5 to 210 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-7
- source: US5345338A
- example: Embodiment 7, tables 13 and 14 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 185.5 to 210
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
| 1 | -0.5 | 559.104 | 5.86 | 6.55 | 17.54 | 227.55 |
| 2 | -0.707 | 488 | 5.21 | 5.37 | 5.67 | 312.35 |
| 3 | -1 | 414.329 | 5 | 5 | 1.9 | 390.37 |
| 4 | -1.414 | 344.277 | 5 | 5.28 | 6.29 | 455.75 |
| 5 | -2 | 281.473 | 5 | 6.17 | 20.17 | 503.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.05 | 7.5 | 1.7810 / 44.6 |  |
| 2 | 123.69 | d2 | air |  |
| 3 | -315 | 2.8 | 1.6830 / 32.1 |  |
| 4 | 42.65 | 7.9 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 100.13 | 7 | 1.6910 / 54.8 |  |
| 7 | -104.94 | d7 | air |  |
| 8 | 250 | 3.5 | 1.5173 / 69.4 |  |
| 9 | 86.25 | d9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185.5 | mm | 0.74 | printed | head of the table |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 185.5 | mm | 0.74 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.1 mm, which proves the table. 845.3 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

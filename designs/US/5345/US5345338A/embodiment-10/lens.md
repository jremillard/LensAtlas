# Zoom lens of a copying machine, 194.1 to 220 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-10
- source: US5345338A
- example: Embodiment 10, tables 19 and 20 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 194.1 to 220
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
| 1 | -0.5 | 589.975 | 5.96 | 18.91 | 235.9 |
| 2 | -0.707 | 512.558 | 5.31 | 5.89 | 326.99 |
| 3 | -1 | 434.305 | 5.1 | 1.8 | 409.55 |
| 4 | -1.414 | 361.631 | 4.96 | 6.63 | 477.53 |
| 5 | -2 | 298.24 | 4.5 | 22.1 | 525.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.82 | 7.9 | 1.7810 / 44.6 |  |
| 2 | 124.39 | d2 | air |  |
| 3 | -330 | 3 | 1.6727 / 32.2 |  |
| 4 | 43.83 | 8.3 | air |  |
| 5 | infinity | 5.25 | air | stop |
| 6 | 100.18 | 7 | 1.6910 / 54.8 |  |
| 7 | -108.73 | d7 | air |  |
| 8 | 261.91 | 3.8 | 1.5176 / 69.4 |  |
| 9 | 86.15 | d9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 194.1 | mm | 0.78 | printed | head of the table |
| f_3 | focal length | position 3 | 220 | mm | 0.88 | printed | head of the table |
| f_5 | focal length | position 5 | 194.1 | mm | 0.78 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.2 mm, which proves the table. 886 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

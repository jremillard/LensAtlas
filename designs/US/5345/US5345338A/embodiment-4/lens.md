# Zoom lens of a copying machine, 186.8 to 211 mm, 0.5 to 2 times, 5 lenses

- lens: US5345338A/embodiment-4
- source: US5345338A
- example: Embodiment 4, tables 7 and 8 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 186.8 to 211
- f_number: 8.0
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
- Stop: surface 7.
- F-number 8 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d2 | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | 529.469 | 18.79 | 6.64 | 5.75 | 264.35 |
| 2 | -0.707 | 479.898 | 5.33 | 5.93 | 2.91 | 330.93 |
| 3 | -1 | 413.753 | 1 | 5.7 | 2 | 402.55 |
| 4 | -1.414 | 341.643 | 2.31 | 5.7 | 5.93 | 469.42 |
| 5 | -2 | 273.555 | 6.38 | 5.7 | 18.14 | 521.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -133.12 | 3.5 | 1.5182 / 59.0 |  |
| 2 | -881.95 | d2 | air |  |
| 3 | 47.8 | 6.3 | 1.7130 / 53.9 |  |
| 4 | 204.01 | d4 | air |  |
| 5 | -179.59 | 4.5 | 1.6398 / 34.6 |  |
| 6 | 42.38 | 4.2 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 74.51 | 5 | 1.7883 / 47.3 |  |
| 9 | -113.97 | d9 | air |  |
| 10 | 240.55 | 3 | 1.5168 / 64.2 |  |
| 11 | 89.52 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 186.8 | mm | 0.75 | printed | head of the table |
| f_3 | focal length | position 3 | 211 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 186.8 | mm | 0.75 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.0 mm, which proves the table. 852 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.

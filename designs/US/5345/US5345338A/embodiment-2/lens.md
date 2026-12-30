# Zoom lens of a copying machine, 185 to 209.2 mm, 0.5 to 2 times, 5 lenses

- lens: US5345338A/embodiment-2
- source: US5345338A
- example: Embodiment 2, tables 3 and 4 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 185 to 209.2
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
| 1 | -0.5 | 521.21 | 21.12 | 6.37 | 5.86 | 260.34 |
| 2 | -0.707 | 473.875 | 5.89 | 5.49 | 2.64 | 327.01 |
| 3 | -1 | 408.915 | 1 | 5.2 | 1.6 | 398.19 |
| 4 | -1.414 | 337.424 | 2.52 | 5.09 | 6.26 | 463.61 |
| 5 | -2 | 269.065 | 7.36 | 4.76 | 21.11 | 512.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -172.29 | 3.8 | 1.5168 / 64.2 |  |
| 2 | infinity | d2 | air |  |
| 3 | 47.4 | 8.3 | 1.6910 / 54.8 |  |
| 4 | 223.75 | d4 | air |  |
| 5 | -135.51 | 3.7 | 1.6259 / 35.7 |  |
| 6 | 44.08 | 5 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 83.42 | 4.9 | 1.7725 / 49.8 |  |
| 9 | -102.52 | d9 | air |  |
| 10 | 200.23 | 3.6 | 1.5168 / 64.2 |  |
| 11 | 88.47 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185 | mm | 0.74 | printed | head of the table |
| f_3 | focal length | position 3 | 209.2 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 185 | mm | 0.74 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.5 mm, which proves the table. 844.7 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.

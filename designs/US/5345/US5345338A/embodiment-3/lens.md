# Zoom lens of a copying machine, 183.7 to 208 mm, 0.5 to 2 times, 5 lenses

- lens: US5345338A/embodiment-3
- source: US5345338A
- example: Embodiment 3, tables 5 and 6 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 183.7 to 208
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
| 1 | -0.5 | 516.022 | 25.75 | 5.28 | 12.37 | 253.84 |
| 2 | -0.707 | 472.414 | 7.01 | 4.84 | 5.65 | 323.35 |
| 3 | -1 | 408.851 | 1 | 4.7 | 3.5 | 395.21 |
| 4 | -1.414 | 336.794 | 3.25 | 4.57 | 9.88 | 458.77 |
| 5 | -2 | 266.498 | 10.3 | 4.17 | 29.81 | 502.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150 | 3.5 | 1.5182 / 59.0 |  |
| 2 | -547.05 | d2 | air |  |
| 3 | 43.3 | 8.2 | 1.6910 / 54.8 |  |
| 4 | 104.81 | d4 | air |  |
| 5 | -141.44 | 2.5 | 1.5927 / 35.4 |  |
| 6 | 42.07 | 3.94 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 79.55 | 4.5 | 1.7435 / 49.2 |  |
| 9 | -95.7 | d9 | air |  |
| 10 | 202.33 | 3.5 | 1.5168 / 64.2 |  |
| 11 | 101.65 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 183.7 | mm | 0.73 | printed | head of the table |
| f_3 | focal length | position 3 | 208 | mm | 0.83 | printed | head of the table |
| f_5 | focal length | position 5 | 183.7 | mm | 0.73 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.0 mm, which proves the table. 839.9 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.

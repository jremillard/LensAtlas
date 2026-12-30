# Zoom lens of a copying machine, 185.8 to 210 mm, 0.5 to 2 times, 5 lenses

- lens: US5345338A/embodiment-1
- source: US5345338A
- example: Embodiment 1, tables 1 and 2 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 185.8 to 210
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
| 1 | -0.5 | 527.39 | 19.16 | 6.26 | 4.78 | 262.04 |
| 2 | -0.707 | 477.874 | 5.43 | 5.69 | 1.92 | 328.72 |
| 3 | -1 | 411.995 | 1 | 5.5 | 1 | 400.14 |
| 4 | -1.414 | 340.094 | 2.37 | 5.39 | 4.77 | 467.01 |
| 5 | -2 | 271.976 | 6.63 | 5.04 | 16.5 | 519.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -142.8 | 3 | 1.5168 / 64.2 |  |
| 2 | -1002.54 | d2 | air |  |
| 3 | 47.69 | 6.1 | 1.7200 / 52.1 |  |
| 4 | 398.98 | d4 | air |  |
| 5 | -152.08 | 4.2 | 1.6545 / 33.9 |  |
| 6 | 42.71 | 5.77 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 81.04 | 5 | 1.7570 / 47.7 |  |
| 9 | -105.55 | d9 | air |  |
| 10 | 210 | 3 | 1.5168 / 64.2 |  |
| 11 | 80.85 | d11 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185.8 | mm | 0.74 | printed | head of the table |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 185.8 | mm | 0.74 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.1 mm, which proves the table. 847.2 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The table was read by an AI from the text of the patent and traced before it was taken.

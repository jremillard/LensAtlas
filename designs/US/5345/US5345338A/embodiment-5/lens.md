# Zoom lens of a copying machine, 185.7 to 210 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-5
- source: US5345338A
- example: Embodiment 5, tables 9 and 10 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 185.7 to 210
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
| 1 | -0.5 | 561.768 | 6.62 | 4 | 16.75 | 231.16 |
| 2 | -0.707 | 489.684 | 6.15 | 3.39 | 5.55 | 315.53 |
| 3 | -1 | 415.653 | 6 | 3.2 | 2 | 393.45 |
| 4 | -1.414 | 345.566 | 6 | 3.42 | 5.75 | 459.56 |
| 5 | -2 | 282.786 | 6 | 4.11 | 17.55 | 509.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.64 | 5.8 | 1.7080 / 53.2 |  |
| 2 | 105.47 | d2 | air |  |
| 3 | -215.95 | 2.6 | 1.6129 / 37.0 |  |
| 4 | 39.98 | 7.3 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 86.43 | 5 | 1.6968 / 56.5 |  |
| 7 | -102.92 | d7 | air |  |
| 8 | 234.51 | 3 | 1.5173 / 69.4 |  |
| 9 | 79.16 | d9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 185.7 | mm | 0.74 | printed | head of the table |
| f_3 | focal length | position 3 | 210 | mm | 0.84 | printed | head of the table |
| f_5 | focal length | position 5 | 185.7 | mm | 0.74 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object and image distances are not printed. The object distances are calculated from the
  printed magnifications. The length from object to image is then the same in all five positions
  within 0.2 mm, which proves the table. 844 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

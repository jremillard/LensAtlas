# Zoom lens of a copying machine, 185.5 to 210 mm, 0.5 to 2 times, 4 lenses

- lens: US5345338A/embodiment-8
- source: US5345338A
- example: Embodiment 8, tables 15 and 16 in text.md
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

| position | magnification | object distance | d2 | d4 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|---|
| 1 | -0.5 | 556.259 | 4.91 | 13.62 | 3.15 | 15.05 | 230.31 |
| 2 | -0.707 | 487.208 | 4.07 | 8.37 | 6.3 | 5.15 | 312.2 |
| 3 | -1 | 414.365 | 3.8 | 6.7 | 7.3 | 2 | 389.13 |
| 4 | -1.414 | 345.1 | 3.8 | 7.16 | 6.84 | 6.56 | 453.84 |
| 5 | -2 | 281.559 | 3.1 | 8.61 | 6.51 | 21.14 | 502.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.77 | 10 | 1.7170 / 47.9 |  |
| 2 | 141.86 | d2 | air |  |
| 3 | -257.04 | 2.4 | 1.6398 / 34.6 |  |
| 4 | 41.83 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 101.59 | 6.3 | 1.6968 / 56.5 |  |
| 7 | -108.62 | d7 | air |  |
| 8 | 250 | 3.5 | 1.5168 / 64.2 |  |
| 9 | 84.03 | d9 | air |  |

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
  within 0.2 mm, which proves the table. 845.5 mm is used for all.
- The table prints the range of the focal length. The longest is at a magnification of -1 and the
  shortest at both ends.
- In the last position d2 is printed as 3.80 again. With it the focal length is 183.8 mm and the
  length from object to image 838.2 mm. With 3.10 both agree with the rest (185.4 and 845.7 mm), and
  no other single digit does this. 3.10 is used.
- The printed spaces d4 and d4' lie before and behind the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.

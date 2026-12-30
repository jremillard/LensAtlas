# Fisheye lens, 9 elements, 3.3 mm

- lens: US10495856B2/table-3
- source: US10495856B2
- example: Example 3, table 3 in text.md
- type: fisheye lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.0
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens in four groups for small digital cameras. The distortion is that of a fisheye
lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.307 | 1.5 | 1.786 / 44.207 |  |
| 2 | 12.887 | 5.395 | air |  |
| 3 | 23.013 | 1 | 1.744 / 44.904 |  |
| 4 | 7.972 | 6.373 | air |  |
| 5 | -35.634 | 1 | 1.593 / 68.327 |  |
| 6 | 8.274 | 8.261 | air |  |
| 7 | 24.994 | 2.451 | 1.835 / 42.729 |  |
| 8 | -31.294 | 0.728 | air |  |
| 9 | 10.096 | 1.991 | 1.773 / 49.613 |  |
| 10 | 14.004 | 5.768 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | infinity | 1.021 | 1.593 / 68.327 |  |
| 13 | -16.128 | 0.096 | air |  |
| 14 | 16.422 | 2.71 | 1.593 / 68.327 |  |
| 15 | -4.977 | 0.5 | 1.847 / 23.791 |  |
| 16 | -69.615 | 4.336 | air |  |
| 17 | infinity | 1.744 | 1.835 / 42.729 |  |
| 18 | -14.814 | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.517 / 64.167 | cover glass |
| 20 | infinity | 2.999 | air |  |
| 21 | infinity | 0.5 | 1.517 / 64.167 | cover glass |
| 22 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

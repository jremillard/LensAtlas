# Lidar receiver lens for long range, five elements, f/1.125, field 10 degrees

- lens: US10557943B2/table-5
- source: US10557943B2
- example: Table 5 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.125
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A fast receiver lens for a lidar in a car by Apple, with five elements, for infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.125 (focal length divided by entrance pupil diameter).
- Half field: 5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.7 | 6.4 | 1.743972 / 44.85 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 9.144 | air | stop |
| 4 | 36 | 8 | 1.717360 / 29.62 |  |
| 5 | 89.65 | 6.12 | air |  |
| 6 | -209.9 | 8 | 1.487490 / 70.41 |  |
| 7 | 23 | 19.167 | air |  |
| 8 | 48.3 | 5 | 1.805180 / 25.36 |  |
| 9 | -81.24 | 1.002 | air |  |
| 10 | 16.5 | 8 | 1.805180 / 25.36 |  |
| 11 | 13.5 | 4.168 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.168 | mm | 1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices of the glasses at the d line, but the lens is made for infrared light
  between 900 and 1000 nm. With the printed indices the focus is 3.29 mm behind the last surface.
  With the indices of the same glasses at 905 nm it is 4.15 mm, and the printed distance of the
  sensor is 4.17 mm. The focal length at 905 nm is 45.0 mm; the patent prints none.
- F-number and field are examples in the text for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

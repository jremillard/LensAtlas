# Lidar receiver lens for medium range, seven elements, f/1.53, field 45 degrees

- lens: US10557943B2/table-4
- source: US10557943B2
- example: Table 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.53
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A fast receiver lens for a lidar in a car by Apple, with seven elements, for infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.53 (focal length divided by entrance pupil diameter).
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.9 | air | stop |
| 2 | -27.52 | 10.75 | 1.784701 / 26.08 |  |
| 3 | -289 | 1.7 | air |  |
| 4 | -165.66 | 8 | 1.804200 / 46.50 |  |
| 5 | -45.74 | 1 | air |  |
| 6 | infinity | 7.5 | 1.804200 / 46.50 |  |
| 7 | -79.9 | 1 | air |  |
| 8 | 76.2 | 8.84 | 1.753930 / 52.27 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 2 | 1.516800 / 64.17 | filter |
| 11 | infinity | 1 | air |  |
| 12 | 43.7 | 15 | 1.743972 / 44.85 |  |
| 13 | -162.65 | 8.5 | 1.805182 / 25.43 |  |
| 14 | 26.16 | 8.013 | air |  |
| 15 | 53 | 15 | 1.696800 / 55.41 |  |
| 16 | 261 | 10.687262 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 10.687262 | mm | 1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices of the glasses at the d line, but the lens is made for infrared light
  between 900 and 1000 nm. With the printed indices the focus is 10.63 mm behind the last surface.
  With the indices of the same glasses at 905 nm it is 10.75 mm, and the printed distance of the
  sensor is 10.69 mm. The focal length at 905 nm is 38.9 mm; the patent prints none.
- F-number and field are examples in the text for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

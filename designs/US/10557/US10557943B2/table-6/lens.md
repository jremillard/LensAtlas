# Lidar receiver lens for short range, six elements, field 60 degrees

- lens: US10557943B2/table-6
- source: US10557943B2
- example: Table 6 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A fast receiver lens for a lidar in a car by Apple, with six elements, for infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -380 | 2.65 | 1.805180 / 25.36 |  |
| 2 | -112.9 | 5.4 | air |  |
| 3 | 19.2 | 5.4 | 1.487490 / 70.41 |  |
| 4 | 6.95 | 5.96 | air |  |
| 5 | infinity | 9.4 | air | stop |
| 6 | -23.33 | 3.6 | 1.805180 / 25.36 |  |
| 7 | -14.4 | 1 | air |  |
| 8 | 127 | 3.7 | 1.805180 / 25.36 |  |
| 9 | -40.16 | 1 | air |  |
| 10 | 17.93 | 6 | 1.805180 / 25.36 |  |
| 11 | 13.243 | 2.681 | air |  |
| 12 | 24.41 | 6 | 1.805180 / 25.36 |  |
| 13 | infinity | 9.853431 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 9.853431 | mm | 1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices of the glasses at the d line, but the lens is made for infrared light
  between 900 and 1000 nm. With the printed indices the focus is 9.07 mm behind the last surface.
  With the indices of the same glasses at 905 nm it is 9.86 mm, and the printed distance of the
  sensor is 9.85 mm. The focal length at 905 nm is 13.9 mm; the patent prints none.
- Aperture: the text gives no F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.

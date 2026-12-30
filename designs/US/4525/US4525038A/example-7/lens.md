# Camera lens, 5 elements, 17.4182 mm, f/4

- lens: US4525038A/example-7
- source: US4525038A
- example: Example 7 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.4182
- f_number: 4
- half_field_deg: 79.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by none named from the patent "Fish eye lens system". It has 5 elements with spherical
surfaces only. The focal length is 17.4182 mm at f/4, with a half field of 79.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.6 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.9 | 1.27 | 1.523 / 59.6 | element 1 |
| 2 | 24.78 | 14.2 | air |  |
| 3 | infinity | 1.9 | 1.492 / 58 | element 2 |
| 4 | 14.02 | 19.3 | air |  |
| 5 | 16.66 | 2.35 | 1.6668 / 33.01 | element 3 |
| 6 | 82.24 | 10.69 | air |  |
| 7 | -221.4 | 2.53 | 1.53113 / 62.15 | element 4 |
| 8 | -7.539 | 0.6 | 1.80518 / 25.43 | element 5 |
| 9 | -14.234 | 38.6576 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.4182 | mm | 0.0697 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 38.6576 | mm | 0.1045092 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is the one the patent names for the invention as a whole, not next to the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

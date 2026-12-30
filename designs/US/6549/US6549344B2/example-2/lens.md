# Camera lens, 7 elements, 1 mm, f/1.43

- lens: US6549344B2/example-2
- source: US6549344B2
- example: Example 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro focus type wide-angle lens
apparatus using the same". It has 7 elements with spherical surfaces only. The focal length is 1 mm
at f/1.43.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.625.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.003 | 0.11 | 1.51633 / 64 | element 1 |
| 2 | 1.686 | 0.62 | air |  |
| 3 | 4.449 | 0.34 | 1.71735 / 29.5 | element 2 |
| 4 | -7.878 | 0.03 | air |  |
| 5 | 2.336 | 0.11 | 1.58913 / 61.2 | element 3 |
| 6 | 0.78 | 0.91 | air |  |
| 7 | infinity | 0.57 | air |  |
| 8 | -7.553 | 0.91 | 1.743 / 49.2 | element 4 |
| 9 | -1.821 | 0.17 | air |  |
| 10 | infinity | 0.45 | air | stop |
| 11 | -21.581 | 0.11 | 1.80517 / 25.4 | element 5 |
| 12 | 1.178 | 0.8 | 1.744 / 44.8 | element 6 |
| 13 | -3.715 | 0.11 | air |  |
| 14 | 2.29 | 0.4 | 1.713 / 53.9 | element 7 |
| 15 | 51.572 | 0 | air |  |
| 16 | infinity | 0.23 | 1.51633 / 64 |  |
| 17 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0045 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.5 | mm | 0.006 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: half of the diagonal of the screen in table 5.
- All lengths are given for a focal length of 1.
- Surface 15 and the glass plate behind it touch (space 0.00).
- Surface 7 is a plane in air of which the table does not say what it is.
- The table was read by an AI from the text of the patent and traced before it was taken.

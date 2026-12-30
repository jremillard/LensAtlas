# Camera lens, 7 elements, 1 mm, f/1.25

- lens: US6549344B2/example-3
- source: US6549344B2
- example: Example 3 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retro focus type wide-angle lens
apparatus using the same". It has 7 elements with spherical surfaces only. The focal length is 1 mm
at f/1.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.765.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.929 | 0.28 | 1.7725 / 49.6 | element 1 |
| 2 | 2.467 | 0.57 | air |  |
| 3 | 4.528 | 0.82 | 1.80517 / 25.4 | element 2 |
| 4 | -10.587 | 0.04 | air |  |
| 5 | 2.793 | 0.19 | 1.7725 / 49.6 | element 3 |
| 6 | 1.023 | 1.07 | air |  |
| 7 | infinity | 0.61 | air |  |
| 8 | -3.218 | 1.05 | 1.71299 / 53.8 | element 4 |
| 9 | -2.322 | 0.36 | air |  |
| 10 | infinity | 0.85 | air | stop |
| 11 | 197.034 | 0.25 | 1.80517 / 25.4 | element 5 |
| 12 | 1.868 | 1.11 | 1.71299 / 53.8 | element 6 |
| 13 | -3.475 | 0.04 | air |  |
| 14 | 2.892 | 0.73 | 1.7725 / 49.6 | element 7 |
| 15 | 2807.55 | 0 | air |  |
| 16 | infinity | 0.96 | 1.51632 / 64 |  |
| 17 | infinity | 1.56 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0045 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.56 | mm | 0.006 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: half of the diagonal of the screen in table 5.
- All lengths are given for a focal length of 1.
- Surface 15 and the glass plate behind it touch (space 0.00).
- Surface 7 is a plane in air of which the table does not say what it is.
- The table was read by an AI from the text of the patent and traced before it was taken.

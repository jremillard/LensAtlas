# Camera lens, 7 elements, 51.6 mm, f/1.4

- lens: US4340279A/master-lens
- source: US4340279A
- example: the master lens in (29) to (31) in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.4
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Rear attachment lens". It has 7 elements
with spherical surfaces only. The focal length is 51.6 mm at f/1.4, with a half field of 22.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.507 | 6.6 | 1.62041 / 60.3 | element 1 |
| 2 | 188.701 | 0.15 | air |  |
| 3 | 26.228 | 4.49 | 1.6935 / 53.2 | element 2 |
| 4 | 46.022 | 0.72 | air |  |
| 5 | 59.856 | 4.49 | 1.58215 / 42.1 | element 3 |
| 6 | 14.933 | 16.82 | air |  |
| 7 | -15.0878 | 1.03 | 1.7552 / 27.5 | element 4 |
| 8 | 763.68 | 5.99 | 1.6935 / 53.2 | element 5 |
| 9 | -24.804 | 0.15 | air |  |
| 10 | -74.82 | 4.59 | 1.8061 / 40.9 | element 6 |
| 11 | -25.8206 | 0.15 | air |  |
| 12 | 107.328 | 3.1 | 1.6935 / 53.2 | element 7 |
| 13 | -133.878 | 36.62972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | the master lens in (29) to (31) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

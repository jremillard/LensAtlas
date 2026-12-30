# Zoom lens, 16 elements, 1.002 to 13.432 mm, f/2.05 to 2.05

- lens: US5856885A/example-4
- source: US5856885A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.002 to 13.432
- f_number: 2.05 to 2.05
- half_field_deg: 31.3 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 1.002 to 13.432 mm at f/2.05 to 2.05, with a half field
of 31.3 to 2.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d20 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.002 | 2.05 | 31.3 | 0.242 | 5.945 | 0.437 | 1.264 | 1.991718 |
| 2 | 3.6743 | 2.4 | 8.9 | 4.013 | 2.174 | 1.202 | 0.499 | 1.993501 |
| 3 | 13.432 | 2.05 | 2.5 | 5.847 | 0.339 | 0.436 | 1.264 | 1.995243 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.292 | 0.311 | 1.84666 / 23.8 | element 1 |
| 2 | 6.868 | 1.373 | 1.6968 / 55.5 | element 2 |
| 3 | -162.261 | 0.019 | air |  |
| 4 | 6.407 | 0.818 | 1.755 / 52.3 | element 3 |
| 5 | 15.617 | d5 | air |  |
| 6 | 8.508 | 0.146 | 1.834 / 37.2 | element 4 |
| 7 | 1.485 | 0.693 | air |  |
| 8 | -7.419 | 0.136 | 1.83481 / 42.7 | element 5 |
| 9 | 4.09 | 0.019 | air |  |
| 10 | 2.553 | 0.649 | 1.84666 / 23.8 | element 6 |
| 11 | -4.858 | 0.075 | air |  |
| 12 | -3.288 | 0.136 | 1.83481 / 42.7 | element 7 |
| 13 | 25.313 | d13 | air |  |
| 14 | -2.368 | 0.116 | 1.6516 / 58.5 | element 8 |
| 15 | -18.519 | d15 | air |  |
| 16 | 4.947 | 0.538 | 1.53172 / 48.9 | element 9 |
| 17 | -3.792 | 0.019 | air |  |
| 18 | 5.127 | 0.6 | 1.51823 / 59 | element 10 |
| 19 | -2.846 | 0.136 | 1.83481 / 42.7 | element 11 |
| 20 | 5.259 | d20 | air |  |
| 21 | 5.948 | 0.528 | 1.84666 / 23.8 | element 12 |
| 22 | -9.024 | 0.526 | air |  |
| 23 | 7.137 | 0.155 | 1.755 / 52.3 | element 13 |
| 24 | 2.306 | 0.167 | air |  |
| 25 | 2.912 | 1.131 | 1.48749 / 70.2 | element 14 |
| 26 | -1.886 | 0.165 | 1.80518 / 25.4 | element 15 |
| 27 | -7.97 | 0.019 | air |  |
| 28 | 7.201 | 0.817 | 1.48749 / 70.2 | element 16 |
| 29 | -3.082 | 0 | air |  |
| 30 | infinity | 4.076 | 1.70154 / 41.1 | beam splitter block |
| 31 | infinity | 1.31 | 1.51633 / 64.1 | beam splitter block |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2_fw | focal length of lens group 2 (surfaces 6 to 13) divided by that of the whole lens in position 1 |  | -1.65 |  | 0.0132 | printed | TABLE IV in text.md |
| f3_fw | focal length of lens group 3 (surfaces 14 to 15) divided by that of the whole lens in position 1 |  | -4.16 |  | 0.0333 | printed | TABLE IV in text.md |
| f5_fw | focal length of lens group 5 (surfaces 21 to 29) divided by that of the whole lens in position 1 |  | 3.64 |  | 0.0291 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens group but does not print the
  distance. The first surface of the fourth group is used.
- The patent prints no focal lengths. They are calculated here; the lens is scaled to a shortest
  focal length of 1 mm.
- The image angle of the middle position is printed as 10.0 degrees. Used here: 17.8 degrees, as in
  the other tables with the same focal lengths. 10.0 would mean half the picture size.
- D_16 is 0.538 in table IV and 0.535 in the claim; the table is used.
- The table was read by an AI from the text of the patent and traced before it was taken.

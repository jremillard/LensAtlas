# Zoom lens, 13 elements, 217.03 to 310.36 mm, f/4.5

- lens: US5257134A/example-3
- source: US5257134A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 217.03 to 310.36
- f_number: 4.5
- half_field_deg: 20.8 to 14.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 217.03 to 310.36 mm at f/4.5, with a half field of 20.8 to 14.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d5 | d13 | d28 |
|---|---|---|---|---|---|
| 1 | 217.03 | 20.8 | 3.01 | 41.37 | 340.9957 |
| 2 | 260.44 | not given | 16.09 | 23.52 | 345.7577 |
| 3 | 310.36 | 14.9 | 24.83 | 2.92 | 357.6133 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.69 | 6.39 | 1.80518 / 25.4 | element 1 |
| 2 | 100.96 | 14.5 | 1.51633 / 64.1 | element 2 |
| 3 | 7210.12 | 0.2 | air |  |
| 4 | 163.98 | 9.2 | 1.51633 / 64.1 | element 3 |
| 5 | 12842.22 | d5 | air |  |
| 6 | 3277.91 | 3.59 | 1.60311 / 60.7 | element 4 |
| 7 | 53.61 | 12.18 | air |  |
| 8 | -147.15 | 2.99 | 1.6968 / 55.5 | element 5 |
| 9 | 177.24 | 1.88 | air |  |
| 10 | 97.41 | 10 | 1.72825 / 28.5 | element 6 |
| 11 | -1165.87 | 26.15 | air |  |
| 12 | -64.07 | 15.81 | 1.51633 / 64.1 | element 7 |
| 13 | -77.1 | d13 | air |  |
| 14 | infinity | 1.91 | air | stop |
| 15 | -3240.04 | 5.54 | 1.51633 / 64.1 | element 8 |
| 16 | -244.27 | 0.2 | air |  |
| 17 | 133.83 | 8.47 | 1.48749 / 70.2 | element 9 |
| 18 | -3292.07 | 14.33 | air |  |
| 19 | -140.38 | 4.06 | 1.66446 / 35.8 | element 10 |
| 20 | -379.99 | 41.75 | air |  |
| 21 | -520.69 | 4.23 | 1.834 / 37.2 | element 11 |
| 22 | 270.93 | 5.07 | air |  |
| 23 | 8466.96 | 9.1 | 1.497 / 81.6 | element 12 |
| 24 | -139.75 | 0.2 | air |  |
| 25 | 441.31 | 11.68 | 1.48749 / 70.2 | element 13 |
| 26 | -158.47 | 5 | air |  |
| 27 | infinity | 15 | 1.51633 / 64.1 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 217.03 | mm | 0.868 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 260.44 | mm | 1.04 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 310.36 | mm | 1.24 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 25 is 441.31, the patent
  text has 411.31. With this number the printed focal lengths follow at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.

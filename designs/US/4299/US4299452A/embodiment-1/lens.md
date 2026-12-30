# Zoom lens, 8 elements, 100 to 190.3 mm, f/4

- lens: US4299452A/embodiment-1
- source: US4299452A
- example: EMBODIMENT 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.3
- f_number: 4
- half_field_deg: 31 to 17.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having two movable lens groups". It
has 8 elements with spherical surfaces only. The focal length is 100 to 190.3 mm at f/4, with a half
field of 31 to 17.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 84.69 | 121.7459 |
| 2 | 150 | 4 | not given | 26.12 | 155.5874 |
| 3 | 190.3 | 4 | 17.52 | 1.32 | 182.8535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.799 | 5 | 1.65844 / 50.9 | element 1 |
| 2 | 58.7639 | 20.95 | air |  |
| 3 | -2567.561 | 3.61 | 1.65844 / 50.9 | element 2 |
| 4 | 109.0964 | 12.06 | air |  |
| 5 | 90.9147 | 9.36 | 1.7552 / 27.5 | element 3 |
| 6 | 185.0424 | d6 | air |  |
| 7 | 107.2556 | 8.17 | 1.60311 / 60.7 | element 4 |
| 8 | -1095.825 | 0.42 | air |  |
| 9 | 66.0308 | 8.51 | 1.60311 / 60.7 | element 5 |
| 10 | 180.8917 | 6.67 | air |  |
| 11 | 83.1661 | 12.61 | 1.60311 / 60.7 | element 6 |
| 12 | 139.4522 | 2.68 | air |  |
| 13 | -463.8195 | 5.12 | 1.80518 / 25.4 | element 7 |
| 14 | 50.2922 | 13.26 | air |  |
| 15 | 219.199 | 8.83 | 1.63636 / 35.4 | element 8 |
| 16 | -100.9856 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | EMBODIMENT 1 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | EMBODIMENT 1 in text.md |
| f_3 | focal length | position 3 | 190.3 | mm | 0.761 | printed | EMBODIMENT 1 in text.md |
| f_front | focal length of the front group |  | -161.11 |  | .3 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the middle position is not printed; 150 is calculated from the middle space.
- The table was read by an AI from the text of the patent and traced before it was taken.

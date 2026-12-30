# Zoom lens, 15 elements, 1 to 9.19 mm, f/1.45 to 1.75

- lens: US4832471A/numerical-example-3
- source: US4832471A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.19
- f_number: 1.45 to 1.75
- half_field_deg: 26.3 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 1 to 9.19 mm at f/1.45 to 1.75, with a half field of 26.3 to 3.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.45 | 26.3 | 0.1807 | 4.1231 | 0.4049 | 0.7085033 |
| 2 | 4.365 | not given | not given | 3.1928 | 0.6097 | 0.9063 | 0.7091408 |
| 3 | 9.19 | 1.75 | 3.1 | 3.9545 | 0.463 | 0.2912 | 0.7103014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.993 | 0.313 | 1.80518 / 25.4 | element 1 |
| 2 | 5.223 | 1.084 | 1.62299 / 58.2 | element 2 |
| 3 | -19.681 | 0.018 | air |  |
| 4 | 4.623 | 0.602 | 1.6228 / 57 | element 3 |
| 5 | 14.249 | d5 | air |  |
| 6 | 19.182 | 0.144 | 1.834 / 37.2 | element 4 |
| 7 | 1.643 | 0.506 | air |  |
| 8 | -1.976 | 0.12 | 1.713 / 53.8 | element 5 |
| 9 | 2.047 | 0.421 | 1.84666 / 23.9 | element 6 |
| 10 | -9.653 | d10 | air |  |
| 11 | -2.835 | 0.12 | 1.6968 / 55.5 | element 7 |
| 12 | -16.268 | d12 | air |  |
| 13 | 15.633 | 0.469 | 1.713 / 53.8 | element 8 |
| 14 | -3.071 | 0.156 | air |  |
| 15 | infinity | 0.241 | air | stop |
| 16 | 4.4 | 0.385 | 1.62299 / 58.2 | element 9 |
| 17 | -13.914 | 0.222 | air |  |
| 18 | -2.994 | 0.144 | 1.84666 / 23.9 | element 10 |
| 19 | -9.877 | 0.018 | air |  |
| 20 | 2.784 | 0.481 | 1.62299 / 58.2 | element 11 |
| 21 | -140.998 | 1.264 | air |  |
| 22 | 2.793 | 0.12 | 1.80518 / 25.4 | element 12 |
| 23 | 1.42 | 0.225 | air |  |
| 24 | -40.349 | 0.301 | 1.51633 / 64.1 | element 13 |
| 25 | -4.754 | 0.018 | air |  |
| 26 | 2.198 | 0.433 | 1.63854 / 55.4 | element 14 |
| 27 | infinity | 0.602 | air |  |
| 28 | infinity | 0.722 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 9.19 | mm | 0.0368 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are in units of the shortest focal length.
- The last glass block stands for filters and the face plate of the video camera.
- The middle focal length and the image distance are not printed. The calculated image stays in
  place to 0.003 at all three positions, which confirms the table.
- The radius and thickness of surface 21 stand in the wrong order in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.

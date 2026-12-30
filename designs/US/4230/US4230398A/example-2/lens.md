# Zoom lens, 17 elements, 1 to 9.5 mm, f/1.4

- lens: US4230398A/example-2
- source: US4230398A
- example: Example 2 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.4
- half_field_deg: 28 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 1 to 9.5 mm at f/1.4, with a half field of 28 to 3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.4625 behind surface 21, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 28 | 0.145 | 5.075 | 0.363 | 1.479773 |
| 2 | 3.345 | 1.4 | not given | 3.281 | 1.275 | 1.027 | 1.480556 |
| 3 | 9.5 | 1.4 | 3 | 4.675 | 0.546 | 0.363 | 1.481974 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.298 | 1.80518 / 25.4 | element 1 |
| 2 | 9.627 | 1.269 | 1.60311 / 61 | element 2 |
| 3 | -29.796 | 0.022 | air |  |
| 4 | 21.705 | 0.671 | 1.6935 / 53.2 | element 3 |
| 5 | -54.469 | 0.022 | air |  |
| 6 | 5.789 | 0.97 | 1.6935 / 53.2 | element 4 |
| 7 | 15.918 | d7 | air |  |
| 8 | 6.566 | 0.149 | 1.7725 / 49.6 | element 5 |
| 9 | 1.806 | 0.671 | air |  |
| 10 | -2.673 | 0.149 | 1.713 / 53.9 | element 6 |
| 11 | 2.223 | 0.522 | 1.80518 / 25.4 | element 7 |
| 12 | 31.55 | d12 | air |  |
| 13 | -3.848 | 0.149 | 1.7725 / 49.6 | element 8 |
| 14 | 10.203 | 0.298 | 1.80518 / 25.4 | element 9 |
| 15 | -35.312 | d15 | air |  |
| 16 | 32.839 | 0.148 | 1.60311 / 61 | element 10 |
| 17 | -6.236 | 0.014 | air |  |
| 18 | 4.831 | 0.418 | 1.60311 / 61 | element 11 |
| 19 | 272.264 | 0.149 | air |  |
| 20 | infinity | 1.642 | 1.51633 / 64.1 | plate |
| 21 | infinity | 0.925 | air |  |
| 22 | 5.295 | 0.462 | 1.60311 / 61 | element 12 |
| 23 | -12.181 | 0.022 | air |  |
| 24 | 4.013 | 0.418 | 1.60311 / 61 | element 13 |
| 25 | 51.757 | 0.208 | air |  |
| 26 | -3.917 | 0.164 | 1.80518 / 25.4 | element 14 |
| 27 | 8.885 | 1.578 | air |  |
| 28 | -19.065 | 0.447 | 1.713 / 53.2 | element 15 |
| 29 | -2.763 | 0.022 | air |  |
| 30 | 2.927 | 0.477 | 1.63636 / 35.4 | element 16 |
| 31 | -3.804 | 0.026 | air |  |
| 32 | -3.254 | 0.149 | 1.80518 / 25.4 | element 17 |
| 33 | 7.613 | 0.194 | air |  |
| 34 | infinity | 1.015 | 1.63854 / 55.4 | plate |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.018 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 3.345 | mm | 0.061 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.17 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All three focal lengths come out 1.5 to 1.6 % longer than printed, while the image stays in place
  within 0.002. So a small misprint sits in the fixed part behind the zoom (surfaces 16 to 33); it
  was not found. The printed focal lengths of the basic objective (surfaces 22 to 33, 3.8744) and of
  its front half (surfaces 22 to 27, 24.6779) are 3.8218 and 18.557 by the table, so part of the
  error is in the front half.
- Stop: the text says that it is ahead of the basic objective, which begins at surface 22. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.

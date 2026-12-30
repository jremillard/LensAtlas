# Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4.1

- lens: US4506958A/embodiment-3
- source: US4506958A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.35
- f_number: 4.1
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 36.22 to 101.35 mm at f/4.1, with a half
field of 31 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d13 | d14 | d28 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.1 | 0.55 | 7.4 | 10.42 | 44.30388 | 31 |
| 2 | 64.376 | 4.1 | 10.49 | 1.402 | 7 | 53.60302 | not given |
| 3 | 101.35 | 4.1 | 16.62 | 0.274 | 0.4 | 61.21362 | 12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.501 | 2.5 | 1.80518 / 25.43 | element 1 |
| 2 | 58.233 | 9 | 1.51633 / 64.15 | element 2 |
| 3 | -106.93 | 0.1 | air |  |
| 4 | 31.261 | 5.2 | 1.72916 / 54.68 | element 3 |
| 5 | 56.152 | d5 | air |  |
| 6 | 53.077 | 1.5 | 1.7725 / 49.66 | element 4 |
| 7 | 15.712 | 3.2 | air |  |
| 8 | 139.937 | 3.4 | 1.60342 / 38.01 | element 5 |
| 9 | -29.521 | 1 | 1.804 / 46.57 | element 6 |
| 10 | 207.838 | 2.8 | air |  |
| 11 | -18.409 | 1 | 1.66687 / 57.33 | element 7 |
| 12 | 28.284 | 3.2 | 1.834 / 37.16 | element 8 |
| 13 | -54.062 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 31.123 | 5.14 | 1.48749 / 70.15 | element 9 |
| 16 | -76.631 | 2.02 | air |  |
| 17 | 1490.2 | 3.3 | 1.48749 / 70.15 | element 10 |
| 18 | -60.161 | 0.1 | air |  |
| 19 | 109.458 | 3 | 1.617 / 62.79 | element 11 |
| 20 | -140.632 | 4.25 | air |  |
| 21 | -22.961 | 2 | 1.84666 / 23.88 | element 12 |
| 22 | -35.748 | 0.2 | air |  |
| 23 | 67.841 | 8.15 | 1.80518 / 25.43 | element 13 |
| 24 | 30.118 | 3.47 | air |  |
| 25 | -1582.82 | 4 | 1.61941 / 60.27 | element 14 |
| 26 | -43.736 | 0.11 | air |  |
| 27 | 45.619 | 5.08 | 1.56101 / 58.63 | element 15 |
| 28 | 108.887 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | Embodiment 3 in text.md |
| f_g1 | focal length of group 1 |  | 60.207 | mm | 0.241 | printed | Embodiment 3 in text.md |
| f_g2 | focal length of group 2 |  | -17.331 | mm | 0.0693 | printed | Embodiment 3 in text.md |
| f_g3 | focal length of group 3 |  | 32.637 | mm | 0.131 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the printed full angles of about 62 and 24 degrees for the whole zoom
  range. The text says that these focal lengths are for 35 mm film.
- The table was read by an AI from the text of the patent and traced before it was taken.

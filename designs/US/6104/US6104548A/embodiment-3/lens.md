# Zoom lens, 9 elements, 1 to 2.36 mm, f/2.09 to 2.91

- lens: US6104548A/embodiment-3
- source: US6104548A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.36
- f_number: 2.09 to 2.91
- half_field_deg: 31.85 to 14.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 1 to 2.36 mm at f/2.09 to 2.91, with a half field of 31.85 to
14.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.09 | 31.85 | 0.17 | 2.03 | 1.15 | 0.19 | 0.4756346 |
| 2 | 1.61 | not given | not given | 1.48 | 0.73 | 0.76 | 0.58 | 0.4707138 |
| 3 | 2.36 | 2.91 | 14.8 | 1.95 | 0.26 | 0.27 | 1.07 | 0.4687693 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.554 | 0.31 | 1.51633 / 64.2 | element 1 |
| 2 | 263.217 | d2 | air |  |
| 3 | 2.789 | 0.19 | 1.804 / 46.6 | element 2 |
| 4 | 1.233 | 0.44 | air |  |
| 5 | -42.527 | 0.16 | 1.804 / 46.6 | element 3 |
| 6 | 1.952 | 0.17 | air |  |
| 7 | 1.886 | 0.41 | 1.68893 / 31.1 | element 4 |
| 8 | 17.734 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.212 | 0.31 | 1.83481 / 42.7 | element 5 |
| 11 | -5.212 | 0.03 | air |  |
| 12 | 1.251 | 0.45 | 1.713 / 53.8 | element 6 |
| 13 | 12.044 | 0.03 | air |  |
| 14 | -14.574 | 0.56 | 1.84666 / 23.8 | element 7 |
| 15 | 0.93 | 0.14 | air |  |
| 16 | 3.101 | 0.41 | 1.804 / 46.6 | element 8 |
| 17 | -3.1 | d17 | air |  |
| 18 | infinity | 0.97 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02124 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.61 | mm | 0.02124 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 2.36 | mm | 0.02124 | printed | Embodiment 3 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 36.41 | mm | 0.291 | printed | table of the conditions in text.md: |F_1|/F_W = 36.41 |
| fg2 | focal length of lens unit 2, surfaces 3 to 8 |  | -2.37 | mm | 0.019 | printed | table of the conditions in text.md: |F_2|/F_W = 2.37 |
| fg3 | focal length of lens unit 3, surfaces 10 to 17 |  | 1.85 | mm | 0.0148 | printed | table of the conditions in text.md: |F_3|/F_W = 1.85 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists the positions in the order 1.00, 2.36, 1.61 under W, M and T, and the heading says
  "f = 1 to 1.61". The half fields 31.85 and 14.8 degrees belong to 1.00 and 2.36, so the positions
  are put in order here.
- Lengths are for a shortest focal length of 1 and have two or three decimals, so the calculated
  focal lengths differ by up to 0.8 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

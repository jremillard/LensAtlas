# Zoom lens, 9 elements, 1 to 2.99 mm, f/2.49 to 3.6

- lens: US6104548A/embodiment-1
- source: US6104548A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.99
- f_number: 2.49 to 3.6
- half_field_deg: 37.25 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 1 to 2.99 mm at f/2.49 to 3.6, with a half field of 37.25 to
14.25 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.49 | 37.25 | 0.24 | 1.93 | 1.93 | 0.71 | 0.701568 |
| 2 | 2.39 | not given | not given | 1.8 | 0.36 | 0.88 | 1.77 | 0.6962385 |
| 3 | 2.99 | 3.6 | 14.25 | 1.79 | 0.38 | 0.33 | 2.31 | 0.7023122 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.935 | 0.72 | 1.51633 / 64.2 | element 1 |
| 2 | 114.032 | d2 | air |  |
| 3 | 3.497 | 0.24 | 1.7725 / 49.6 | element 2 |
| 4 | 1.147 | 0.58 | air |  |
| 5 | -4.799 | 0.19 | 1.804 / 46.6 | element 3 |
| 6 | 2.491 | 0.25 | air |  |
| 7 | 2.433 | 0.53 | 1.69895 / 30.1 | element 4 |
| 8 | -51.97 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 6.674 | 0.33 | 1.83481 / 42.7 | element 5 |
| 11 | -6.674 | 0.04 | air |  |
| 12 | 1.54 | 0.58 | 1.72 / 50.3 | element 6 |
| 13 | 6.308 | 0.07 | air |  |
| 14 | -7.12 | 0.33 | 1.84666 / 23.8 | element 7 |
| 15 | 1.423 | 0.12 | air |  |
| 16 | 5.516 | 0.62 | 1.804 / 46.6 | element 8 |
| 17 | -2.394 | d17 | air |  |
| 18 | infinity | 1.19 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02691 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 2.39 | mm | 0.02691 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 2.99 | mm | 0.02691 | printed | Embodiment 1 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 12.09 | mm | 0.0967 | printed | table of the conditions in text.md: |F_1|/F_W = 12.09 |
| fg2 | focal length of lens unit 2, surfaces 3 to 8 |  | -1.71 | mm | 0.0137 | printed | table of the conditions in text.md: |F_2|/F_W = 1.71 |
| fg3 | focal length of lens unit 3, surfaces 10 to 17 |  | 2.347 | mm | 0.0188 | printed | table of the conditions in text.md: |F_3|/F_W = 2.347 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1 and have two or three decimals, so the calculated
  focal lengths differ by up to 0.8 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

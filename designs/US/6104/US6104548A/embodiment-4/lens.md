# Zoom lens, 9 elements, 1 to 3.98 mm, f/2.3 to 3.6

- lens: US6104548A/embodiment-4
- source: US6104548A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.98
- f_number: 2.3 to 3.6
- half_field_deg: 37.2 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 1 to 3.98 mm at f/2.3 to 3.6, with a half field of 37.2 to 10.8
degrees. The table gives 3 positions.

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
| 1 | 1 | 2.3 | 37.2 | 0.24 | 2.68 | 2.2 | 0.71 | 0.682912 |
| 2 | 3.11 | not given | not given | 2.58 | 0.34 | 0.95 | 1.96 | 0.6673211 |
| 3 | 3.98 | 3.6 | 10.8 | 2.54 | 0.38 | 0.31 | 2.61 | 0.6480661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.381 | 0.99 | 1.51633 / 64.2 | element 1 |
| 2 | 39.933 | d2 | air |  |
| 3 | 3.995 | 0.24 | 1.7725 / 49.6 | element 2 |
| 4 | 1.317 | 0.73 | air |  |
| 5 | -6.892 | 0.19 | 1.804 / 46.6 | element 3 |
| 6 | 2.434 | 0.23 | air |  |
| 7 | 2.412 | 0.53 | 1.69895 / 30.1 | element 4 |
| 8 | 47.272 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 7.011 | 0.32 | 1.804 / 46.6 | element 5 |
| 11 | -7.011 | 0.04 | air |  |
| 12 | 1.44 | 0.62 | 1.6968 / 55.5 | element 6 |
| 13 | 5.617 | 0.08 | air |  |
| 14 | -9.201 | 0.24 | 1.84666 / 23.8 | element 7 |
| 15 | 1.364 | 0.14 | air |  |
| 16 | 5.547 | 0.55 | 1.834 / 37.2 | element 8 |
| 17 | -2.806 | d17 | air |  |
| 18 | infinity | 1.19 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.03582 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.11 | mm | 0.03582 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 3.98 | mm | 0.03582 | printed | Embodiment 4 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 11.93 | mm | 0.0954 | printed | table of the conditions in text.md: |F_1|/F_W = 11.93 |
| fg2 | focal length of lens unit 2, surfaces 3 to 8 |  | -1.854 | mm | 0.0148 | printed | table of the conditions in text.md: |F_2|/F_W = 1.854 |
| fg3 | focal length of lens unit 3, surfaces 10 to 17 |  | 2.449 | mm | 0.0196 | printed | table of the conditions in text.md: |F_3|/F_W = 2.449 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1 and have two or three decimals, so the calculated
  focal lengths differ by up to 0.8 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

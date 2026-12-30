# Zoom lens, 9 elements, 1 to 2.92 mm, f/2.3 to 3.3

- lens: US6104548A/embodiment-2
- source: US6104548A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.92
- f_number: 2.3 to 3.3
- half_field_deg: 32.1 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 1 to 2.92 mm at f/2.3 to 3.3, with a half field of 32.1 to 12.1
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
| 1 | 1 | 2.3 | 32.1 | 0.2 | 1.59 | 1.44 | 0.59 | 0.5777275 |
| 2 | 2.34 | not given | not given | 1.46 | 0.33 | 0.67 | 1.36 | 0.5847784 |
| 3 | 2.92 | 3.3 | 12.1 | 1.5 | 0.3 | 0.28 | 1.75 | 0.5795594 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.578 | 0.47 | 1.51633 / 64.2 | element 1 |
| 2 | 21.337 | d2 | air |  |
| 3 | 3.688 | 0.2 | 1.83481 / 42.7 | element 2 |
| 4 | 1.006 | 0.34 | air |  |
| 5 | -4.683 | 0.16 | 1.83481 / 42.7 | element 3 |
| 6 | 2.112 | 0.18 | air |  |
| 7 | 2.046 | 0.39 | 1.69895 / 30.1 | element 4 |
| 8 | -7.857 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 6.793 | 0.29 | 1.834 / 37.2 | element 5 |
| 11 | -6.793 | 0.03 | air |  |
| 12 | 1.171 | 0.41 | 1.72 / 50.3 | element 6 |
| 13 | 13.242 | 0.04 | air |  |
| 14 | -9.959 | 0.43 | 1.84666 / 23.8 | element 7 |
| 15 | 0.976 | 0.11 | air |  |
| 16 | 3.088 | 0.33 | 1.83481 / 42.7 | element 8 |
| 17 | -3.088 | d17 | air |  |
| 18 | infinity | 0.98 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02628 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.34 | mm | 0.02628 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2.92 | mm | 0.02628 | printed | Embodiment 2 in text.md |
| fg1 | focal length of lens unit 1, surfaces 1 to 2 |  | 8.237 | mm | 0.0659 | printed | table of the conditions in text.md: |F_1|/F_W = 8.237 |
| fg2 | focal length of lens unit 2, surfaces 3 to 8 |  | -1.58 | mm | 0.0126 | printed | table of the conditions in text.md: |F_2|/F_W = 1.58 |
| fg3 | focal length of lens unit 3, surfaces 10 to 17 |  | 1.935 | mm | 0.0155 | printed | table of the conditions in text.md: |F_3|/F_W = 1.935 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a shortest focal length of 1 and have two or three decimals, so the calculated
  focal lengths differ by up to 0.8 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

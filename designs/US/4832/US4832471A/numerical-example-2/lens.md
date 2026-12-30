# Zoom lens, 15 elements, 1 to 9.19 mm, f/1.45 to 1.75

- lens: US4832471A/numerical-example-2
- source: US4832471A
- example: Numerical Example 2 in text.md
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
| 1 | 1 | 1.45 | 26.3 | 0.1602 | 4.4474 | 0.4202 | 1.073297 |
| 2 | 3.7025 | not given | not given | 3.1722 | 1.0659 | 0.7896 | 1.074193 |
| 3 | 9.19 | 1.75 | 3.1 | 4.2615 | 0.4241 | 0.3422 | 1.076058 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.148 | 0.313 | 1.80518 / 25.4 | element 1 |
| 2 | 5.556 | 1.096 | 1.61272 / 58.7 | element 2 |
| 3 | -24.095 | 0.018 | air |  |
| 4 | 4.868 | 0.602 | 1.62299 / 58.2 | element 3 |
| 5 | 15.485 | d5 | air |  |
| 6 | 11.836 | 0.144 | 1.834 / 37.2 | element 4 |
| 7 | 1.653 | 0.546 | air |  |
| 8 | -2.032 | 0.12 | 1.6968 / 55.5 | element 5 |
| 9 | 2.304 | 0.421 | 1.84666 / 23.9 | element 6 |
| 10 | -9.521 | d10 | air |  |
| 11 | -2.427 | 0.12 | 1.6968 / 55.5 | element 7 |
| 12 | -20.226 | d12 | air |  |
| 13 | 11.427 | 0.469 | 1.713 / 53.8 | element 8 |
| 14 | -2.901 | 0.156 | air |  |
| 15 | infinity | 0.241 | air | stop |
| 16 | 3.896 | 0.385 | 1.62299 / 58.2 | element 9 |
| 17 | -44.828 | 0.224 | air |  |
| 18 | -2.97 | 0.144 | 1.84666 / 23.9 | element 10 |
| 19 | -9.801 | 0.018 | air |  |
| 20 | 2.348 | 0.481 | 1.63854 / 55.4 | element 11 |
| 21 | 7.946 | 1.055 | air |  |
| 22 | 2.425 | 0.12 | 1.80518 / 25.4 | element 12 |
| 23 | 1.398 | 0.246 | air |  |
| 24 | 7.955 | 0.253 | 1.51633 / 64.1 | element 13 |
| 25 | -22.51 | 0.018 | air |  |
| 26 | 2.201 | 0.385 | 1.63854 / 55.4 | element 14 |
| 27 | infinity | 0.602 | air |  |
| 28 | infinity | 0.722 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 9.19 | mm | 0.0368 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are in units of the shortest focal length.
- The last glass block stands for filters and the face plate of the video camera.
- The middle focal length and the image distance are not printed. The calculated image stays in
  place to 0.003 at all three positions, which confirms the table.
- The index of the sixth element is labelled D6 instead of N6 in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.

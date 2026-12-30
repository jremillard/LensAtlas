# Zoom lens, 13 elements, 100 to 282 mm, f/4 to 4.5

- lens: US4509833A/example-7
- source: US4509833A
- example: Example 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 282
- f_number: 4 to 4.5
- half_field_deg: 36.8 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification wide angle zoom
lens". It has 13 elements with spherical surfaces only. The focal length is 100 to 282 mm at f/4 to
4.5, with a half field of 36.8 to 14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d25 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.8 | 142.62 | 4.08 | 125.8028 |
| 2 | 192.5 | not given | not given | 38.58 | 26.27 | 168.8939 |
| 3 | 282 | 4.5 | 14.75 | 2.69 | 46.83 | 208.8026 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 450.19 | 15.6 | 1.60311 / 60.7 | element 1 |
| 2 | infinity | 0.41 | air |  |
| 3 | 254.91 | 6.6 | 1.804 / 46.6 | element 2 |
| 4 | 74.26 | 30.85 | air |  |
| 5 | 1204.96 | 15.6 | 1.63636 / 35.4 | element 3 |
| 6 | -212.06 | 2.68 | air |  |
| 7 | -191.28 | 4.81 | 1.804 / 46.6 | element 4 |
| 8 | 309.12 | 3.85 | air |  |
| 9 | 119.84 | 10.34 | 1.80518 / 25.4 | element 5 |
| 10 | 214.93 | d10 | air |  |
| 11 | 152.88 | 10.17 | 1.713 / 53.8 | element 6 |
| 12 | -3599.03 | 0.45 | air |  |
| 13 | 88.56 | 10.24 | 1.7725 / 49.6 | element 7 |
| 14 | 173.85 | 10.82 | air |  |
| 15 | 88.57 | 9.17 | 1.6968 / 55.5 | element 8 |
| 16 | 187.04 | 3.4 | air |  |
| 17 | 1411.42 | 7.73 | 1.84666 / 23.9 | element 9 |
| 18 | 58.88 | 7.49 | air |  |
| 19 | 223.89 | 19.65 | 1.7495 / 35.3 | element 10 |
| 20 | -171.18 | d20 | air |  |
| 21 | -886.8 | 6.01 | 1.56732 / 42.8 | element 11 |
| 22 | -263.09 | 3.68 | 1.79952 / 42.2 | element 12 |
| 23 | 197.27 | 9.28 | air |  |
| 24 | 258.37 | 7.87 | 1.64769 / 33.8 | element 13 |
| 25 | -533.85 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 192.5 | mm | 0.77 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 282 | mm | 1.13 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm within the second lens group (surfaces 11 to 20). The place is
  not printed; surface 16 is a guess.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 13 elements, 29 to 82.1 mm, f/4 to 4.5

- lens: US4684223A/example-6
- source: US4684223A
- example: Example 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 82.1
- f_number: 4 to 4.5
- half_field_deg: 36.8 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of the rear focusing type". It has
13 elements with spherical surfaces only. The focal length is 29 to 82.1 mm at f/4 to 4.5, with a
half field of 36.8 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d20 | d25 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4 | 36.8 | 41.51 | 1.187 | 36.61539 |
| 2 | 56 | not given | not given | 11.229 | 7.647 | 49.15798 |
| 3 | 82.1 | 4.5 | 14.7 | 0.784 | 13.631 | 60.7763 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.024 | 4.45 | 1.60311 / 60.7 | element 1 |
| 2 | 642381.687 | 0.12 | air |  |
| 3 | 74.19 | 1.92 | 1.804 / 46.6 | element 2 |
| 4 | 21.614 | 8.98 | air |  |
| 5 | 350.693 | 4.54 | 1.63636 / 35.4 | element 3 |
| 6 | -61.719 | 0.78 | air |  |
| 7 | -55.671 | 1.4 | 1.804 / 46.6 | element 4 |
| 8 | 89.969 | 1.12 | air |  |
| 9 | 34.879 | 3.01 | 1.80518 / 25.4 | element 5 |
| 10 | 62.555 | d10 | air |  |
| 11 | 44.496 | 2.96 | 1.713 / 53.8 | element 6 |
| 12 | -1047.465 | 0.13 | air |  |
| 13 | 25.777 | 2.98 | 1.7725 / 49.6 | element 7 |
| 14 | 50.599 | 3.15 | air |  |
| 15 | 25.778 | 2.67 | 1.6968 / 55.5 | element 8 |
| 16 | 54.439 | 0.99 | air |  |
| 17 | 410.781 | 2.25 | 1.84666 / 23.9 | element 9 |
| 18 | 17.137 | 2.18 | air |  |
| 19 | 65.163 | 5.72 | 1.7495 / 35.3 | element 10 |
| 20 | -49.823 | d20 | air |  |
| 21 | -258.095 | 1.75 | 1.56732 / 42.8 | element 11 |
| 22 | -76.57 | 1.07 | 1.79952 / 42.2 | element 12 |
| 23 | 57.414 | 2.7 | air |  |
| 24 | 75.198 | 2.29 | 1.64769 / 33.8 | element 13 |
| 25 | -155.372 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 56 | mm | 0.224 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 82.1 | mm | 0.328 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

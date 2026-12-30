# Zoom lens, 14 elements, 28.85 to 97 mm, f/4.1

- lens: US4172635A/embodiment
- source: US4172635A
- example: Table (Embodiment) in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 97
- f_number: 4.1
- half_field_deg: 37.5 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 28.85 to 97 mm at f/4.1, with a half
field of 37.5 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d25 |
|---|---|---|---|---|---|---|
| 1 | 28.85 | 4.1 | 37.5 | 0.63 | 36.906 | 48.71718 |
| 2 | 50 | 4.1 | not given | 0.63 | 13.811 | 70.52369 |
| 3 | 97 | 4.1 | 12 | 32.397 | 4.383 | 70.52349 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.67 | 1.7 | 1.8052 / 25.4 | element 1 |
| 2 | 60.98 | 8.2 | 1.7495 / 50.1 | element 2 |
| 3 | 526 | 0.1 | air |  |
| 4 | 73.56 | 4.7 | 1.7495 / 50.1 | element 3 |
| 5 | 284.8 | d5 | air |  |
| 6 | 176.63 | 1.5 | 1.7495 / 50.1 | element 4 |
| 7 | 20.88 | 8.3 | air |  |
| 8 | 282.3 | 3.94 | 1.8052 / 25.4 | element 5 |
| 9 | -55.56 | 1.2 | 1.7495 / 50.1 | element 6 |
| 10 | 55.58 | 11.5 | air |  |
| 11 | 27.23 | 2.2 | 1.8052 / 25.4 | element 7 |
| 12 | 30.16 | d12 | air |  |
| 13 | 29.9 | 4 | 1.5176 / 53.5 | element 8 |
| 14 | -177.28 | 0.1 | air |  |
| 15 | 34.25 | 4 | 1.5176 / 53.5 | element 9 |
| 16 | 186.87 | 0.1 | air |  |
| 17 | 33.48 | 4.5 | 1.5176 / 53.5 | element 10 |
| 18 | -40 | 1 | 1.7495 / 50.1 | element 11 |
| 19 | 50.61 | 3.5 | air |  |
| 20 | -185.16 | 2 | 1.8052 / 25.4 | element 12 |
| 21 | 25.31 | 2 | air |  |
| 22 | -1719 | 3 | 1.5176 / 53.5 | element 13 |
| 23 | -30.41 | 0.1 | air |  |
| 24 | 57.53 | 3 | 1.5176 / 53.5 | element 14 |
| 25 | -224 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | Table (Embodiment) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table (Embodiment) in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | Table (Embodiment) in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 100 | mm | 0.3 | printed | text.md, below the table |
| f_b | focal length of the second group | surfaces 6 to 12 | -25.64 | mm | 0.06 | printed | text.md, below the table |
| f_c | focal length of the third group | surfaces 13 to 25 | 40.27 | mm | 0.1 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays at 70.52 from the long position to the middle one, as the text says of the third
  group.
- The patent prints the half field only for the two ends.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 13 elements, 24 to 50 mm, f/4

- lens: US4147410A/embodiment-1
- source: US4147410A
- example: Table 1 (Embodiment 1) in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 50
- f_number: 4
- half_field_deg: 23.5 to 42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Two group wide angle zoom lens
system". It has 13 elements with spherical surfaces only. The focal length is 24 to 50 mm at f/4,
with a half field of 23.5 to 42 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d24 |
|---|---|---|---|---|---|
| 1 | 50 | 4 | 23.5 | 1.66 | 59.4964 |
| 2 | 35 | 4 | not given | 11.96 | 47.61587 |
| 3 | 24 | 4 | 42 | 27.93 | 38.32362 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.69 | 6 | 1.6 / 64.4 | element 1 |
| 2 | 417.7 | 0.2 | air |  |
| 3 | 73.24 | 1.5 | 1.7435 / 49.2 | element 2 |
| 4 | 21.13 | 7.5 | air |  |
| 5 | 148.3 | 1.5 | 1.7435 / 49.2 | element 3 |
| 6 | 32.7 | 3.5 | air |  |
| 7 | 129.8 | 4 | 1.7106 / 43.3 | element 4 |
| 8 | -86.7 | 1 | 1.6385 / 55.7 | element 5 |
| 9 | 66.78 | 2.5 | air |  |
| 10 | 33.47 | 3 | 1.7174 / 29.4 | element 6 |
| 11 | 78.98 | d11 | air |  |
| 12 | 53.95 | 2.5 | 1.5168 / 64 | element 7 |
| 13 | -159.9 | 0.1 | air |  |
| 14 | 19.8 | 3.36 | 1.5168 / 64 | element 8 |
| 15 | 136.34 | 0.1 | air |  |
| 16 | 22.44 | 2 | 1.5168 / 64 | element 9 |
| 17 | 32.82 | 4.5 | air |  |
| 18 | -61.82 | 2 | 1.8052 / 25.4 | element 10 |
| 19 | -24.57 | 0.8 | 1.7569 / 29.7 | element 11 |
| 20 | 18.24 | 2.19 | air |  |
| 21 | -57.47 | 2 | 1.5168 / 64 | element 12 |
| 22 | -20.76 | 0.1 | air |  |
| 23 | 38.02 | 2.3 | 1.6 / 64.4 | element 13 |
| 24 | -375.8 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 1.5 | printed | Table 1 (Embodiment 1) in text.md |
| f_2 | focal length | position 2 | 35 | mm | 1.5 | printed | Table 1 (Embodiment 1) in text.md |
| f_3 | focal length | position 3 | 24 | mm | 1.5 | printed | Table 1 (Embodiment 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are round numbers. The table gives 48.59, 35.08 and 24.51. Description
  and claim print the same table and the light comes together well at all positions, so the numbers
  are kept.
- The patent prints the half field only for the two ends.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.

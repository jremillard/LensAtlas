# Zoom lens, 13 elements, 24 to 50 mm, f/4

- lens: US4147410A/embodiment-2
- source: US4147410A
- example: Table 2 (Embodiment 2) in text.md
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
| 1 | 50 | 4 | 23.5 | 1.7 | 55.52492 |
| 2 | 35 | 4 | not given | 15.7 | 44.54343 |
| 3 | 24 | 4 | 42 | 35.5 | 36.76426 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.282 | 5.5 | 1.6129 / 37 | element 1 |
| 2 | 245.72 | 0.2 | air |  |
| 3 | 68.959 | 1.5 | 1.7425 / 52.2 | element 2 |
| 4 | 22.913 | 8 | air |  |
| 5 | 106.47 | 4.5 | 1.7352 / 40.9 | element 3 |
| 6 | -122.3 | 1 | 1.7003 / 47.7 | element 4 |
| 7 | 36.438 | 3.9 | air |  |
| 8 | 131.29 | 1.2 | 1.713 / 53.9 | element 5 |
| 9 | 80.156 | 2.5 | air |  |
| 10 | 30.936 | 4 | 1.6259 / 35.7 | element 6 |
| 11 | 59.16 | d11 | air |  |
| 12 | 53.715 | 3.5 | 1.5891 / 61.1 | element 7 |
| 13 | -80.203 | 1 | 1.5762 / 41.4 | element 8 |
| 14 | -152.44 | 0.1 | air |  |
| 15 | 21.005 | 4 | 1.5168 / 64 | element 9 |
| 16 | 115.51 | 0.1 | air |  |
| 17 | 24.086 | 2 | 1.5168 / 64 | element 10 |
| 18 | 34.24 | 4 | air |  |
| 19 | -75.602 | 1.8 | 1.7569 / 31.8 | element 11 |
| 20 | 19.944 | 2.9 | air |  |
| 21 | -66.497 | 2.7 | 1.651 / 55.8 | element 12 |
| 22 | -31.604 | 0.1 | air |  |
| 23 | 114.9 | 3 | 1.651 / 55.8 | element 13 |
| 24 | -49.29 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 1.5 | printed | Table 2 (Embodiment 2) in text.md |
| f_2 | focal length | position 2 | 35 | mm | 1.5 | printed | Table 2 (Embodiment 2) in text.md |
| f_3 | focal length | position 3 | 24 | mm | 1.5 | printed | Table 2 (Embodiment 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are round numbers. The table gives 48.88, 34.60 and 24.48. Description
  and claim print the same table and the light comes together well at all positions, so the numbers
  are kept.
- The patent prints the half field only for the two ends.
- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.

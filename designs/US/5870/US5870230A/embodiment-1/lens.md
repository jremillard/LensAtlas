# Zoom lens, 9 elements, 57.4 to 165.8 mm, f/4.61 to 5.55

- lens: US5870230A/embodiment-1
- source: US5870230A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.4 to 165.8
- f_number: 4.61 to 5.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 57.4 to 165.8 mm at f/4.61 to 5.55. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 57.4 | 4.61 | not given | 1.129 | 25.791 | 20.587 | 30.125378 |
| 2 | 98.7 | 5.38 | not given | 22.582 | 12.985 | 11.94 | 47.72915 |
| 3 | 165.8 | 5.55 | not given | 45.635 | 1.35 | 0.522 | 65.328566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.535 | 1.85 | 1.84666 / 23.82 | element 1 |
| 2 | 40.872 | 0.25 | air |  |
| 3 | 43.289 | 5.5 | 1.6968 / 56.47 | element 2 |
| 4 | -1011.542 | 1 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | -48.633 | 1 | 1.6968 / 56.47 | element 3 |
| 7 | 56.72 | 5.2 | air |  |
| 8 | -341.045 | 1.8 | 1.8335 / 21 | element 4 |
| 9 | -71.385 | d9 | air |  |
| 10 | infinity | 9 | air |  |
| 11 | -155.628 | 1 | 1.76182 / 26.55 | element 5 |
| 12 | 46.061 | 0.37 | air |  |
| 13 | 86.703 | 2.75 | 1.6968 / 56.47 | element 6 |
| 14 | -41.957 | 0.15 | air |  |
| 15 | 29.741 | 3.5 | 1.48749 / 70.44 | element 7 |
| 16 | -66.045 | d16 | air |  |
| 17 | -343.007 | 2.3 | 1.75 / 25.17 | element 8 |
| 18 | -40.93 | 0.7 | air |  |
| 19 | -42.274 | 1 | 1.7725 / 49.77 | element 9 |
| 20 | 36.932 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.4 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 98.7 | mm | 0.395 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 165.8 | mm | 0.663 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

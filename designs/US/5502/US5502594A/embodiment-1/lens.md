# Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7

- lens: US5502594A/embodiment-1
- source: US5502594A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.6 to 5.7
- half_field_deg: 14.83 to 6.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens incorporating vibration-proofing
function". It has 10 elements with spherical surfaces only. The focal length is 82 to 196 mm at
f/4.6 to 5.7, with a half field of 14.83 to 6.08 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | 14.83 | 2.1562 | 4.1898 | 24.9438 | 22.0952 | 43.0664 |
| 2 | 135 | not given | not given | 23.7506 | 2.719 | 14.675 | 12.2404 | 64.6608 |
| 3 | 196 | 5.7 | 6.08 | 39.4991 | 8.8577 | 2.8315 | 2.1968 | 80.4093 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.631 | 2.2 | 1.86074 / 23 | element 1 |
| 2 | 39.941 | 0.5 | air |  |
| 3 | 42 | 6 | 1.5186 / 69.9 | element 2 |
| 4 | -253.597 | d4 | air |  |
| 5 | -46.982 | 1.5 | 1.67003 / 47.1 | element 3 |
| 6 | 37.449 | 3 | 1.7552 / 27.6 | element 4 |
| 7 | -154.003 | d7 | air |  |
| 8 | -250.166 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 78.415 | d9 | air |  |
| 10 | 152.812 | 3 | 1.58267 / 46.4 | element 6 |
| 11 | -37.057 | 0.2 | air |  |
| 12 | 50.036 | 4.5 | 1.56384 / 60.7 | element 7 |
| 13 | -31.136 | 1.7 | 1.80458 / 25.5 | element 8 |
| 14 | -354.68 | d14 | air |  |
| 15 | -488.183 | 3 | 1.7847 / 26.1 | element 9 |
| 16 | -46.681 | 2.07 | air |  |
| 17 | -50.713 | 1.5 | 1.6935 / 53.7 | element 10 |
| 18 | 35.916 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it is in the fourth lens group. It does not say at what distance, so surface 10 next to it
  is used.

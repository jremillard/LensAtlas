# Zoom lens, 14 elements, 106 to 214 mm

- lens: US5764419A/embodiment-1
- source: US5764419A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 106 to 214
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Telecentric zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 106 to 214 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 106 | not given | not given | 3.43 | 40.92 | 3.3 | 22.747383 |
| 2 | 214 | not given | not given | 42.94 | 2.78 | 1.93 | 19.352407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.604 | 4 | 1.80518 / 25.44 | element 1 |
| 2 | 114.6 | 12.5 | 1.5168 / 64.11 | element 2 |
| 3 | -1845.349 | 0.2 | air |  |
| 4 | 101.182 | 11 | 1.5168 / 64.11 | element 3 |
| 5 | 1191.436 | d5 | air |  |
| 6 | 358.778 | 3 | 1.7725 / 49.64 | element 4 |
| 7 | 59.052 | 30 | air |  |
| 8 | -76.082 | 3 | 1.5891 / 61.17 | element 5 |
| 9 | 83.466 | 7 | 1.80518 / 25.44 | element 6 |
| 10 | -16832.776 | d10 | air |  |
| 11 | -139.625 | 2 | 1.5168 / 64.11 | element 7 |
| 12 | 466.177 | d12 | air |  |
| 13 | 215.18 | 5 | 1.6477 | element 8 |
| 14 | -110.333 | 0.2 | air |  |
| 15 | 40.69 | 7 | 1.5407 / 47.22 | element 9 |
| 16 | -290.06 | 3.2 | 1.8061 / 40.93 | element 10 |
| 17 | 44.492 | 122.3 | air |  |
| 18 | -1191.86 | 14 | 1.497 / 81.6 | element 11 |
| 19 | -130.847 | 0.2 | air |  |
| 20 | 555.052 | 16 | 1.497 / 81.6 | element 12 |
| 21 | -177.528 | 0.3 | air |  |
| 22 | 197.911 | 20 | 1.497 / 81.6 | element 13 |
| 23 | -197.898 | 4 | 1.7569 / 31.69 | element 14 |
| 24 | 554.833 | 20.9 | air |  |
| 25 | infinity | 110 | 1.5168 / 64.11 |  |
| 26 | infinity | 185 | 1.5152 / 35.29 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 106 | mm | 0.424 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 214 | mm | 0.856 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 8 elements, 28.807 to 53.484 mm, f/3.6 to 6.68

- lens: US5353163A/embodiment-5
- source: US5353163A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.807 to 53.484
- f_number: 3.6 to 6.68
- half_field_deg: 36.55 to 22.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements with
spherical surfaces only. The focal length is 28.807 to 53.484 mm at f/3.6 to 6.68, with a half field
of 36.55 to 22.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 28.8066 | 3.6 | 36.55 | 13.7672 | 7.796674 |
| 2 | 37.9897 | not given | not given | 8.3752 | 19.592118 |
| 3 | 53.4836 | 6.68 | 22.35 | 3.4752 | 39.492945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.859 | 2 | 1.5186 / 69.9 | element 1 |
| 2 | 19.388 | 7 | air |  |
| 3 | 24.521 | 3 | 1.54814 / 45.9 | element 2 |
| 4 | 136.978 | 0.3 | air |  |
| 5 | 13.789 | 2.7 | 1.51823 / 59 | element 3 |
| 6 | 31.717 | 2.7 | air |  |
| 7 | -15.651 | 2.5 | 1.834 / 37.3 | element 4 |
| 8 | 17.163 | 4.3 | 1.51835 / 60.3 | element 5 |
| 9 | -12.474 | 0.2 | air |  |
| 10 | 24.89 | 2 | 1.6172 / 54 | element 6 |
| 11 | -47.535 | d11 | air |  |
| 12 | -18.716 | 1.9 | 1.80458 / 25.5 | element 7 |
| 13 | -15.044 | 5 | air |  |
| 14 | -12.495 | 1.3 | 1.79631 / 40.9 | element 8 |
| 15 | -54.769 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8066 | mm | 0.115 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.7971 | mm | 0.0312 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 37.9897 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.5932 | mm | 0.0784 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 53.4836 | mm | 0.214 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.4958 | mm | 0.158 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 11 next to it is used.

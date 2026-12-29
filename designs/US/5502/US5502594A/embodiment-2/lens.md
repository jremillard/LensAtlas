# Zoom lens, 10 elements, 82 to 196 mm, f/4.62 to 5.7

- lens: US5502594A/embodiment-2
- source: US5502594A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 4.62 to 5.7
- half_field_deg: 14.62 to 6.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens incorporating vibration-proofing
function". It has 10 elements with spherical surfaces only. The focal length is 82 to 196 mm at
f/4.62 to 5.7, with a half field of 14.62 to 6.04 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d14 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 4.62 | 14.62 | 2.8064 | 2.981 | 24.5298 | 23.3891 | 40.60113 |
| 2 | 135 | not given | not given | 24.7099 | 0.5461 | 14.9373 | 13.513 | 62.50322 |
| 3 | 196 | 5.7 | 6.04 | 39.955 | 7.4257 | 2.7893 | 3.5363 | 77.74795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.993 | 2.2 | 1.80458 / 25.5 | element 1 |
| 2 | 37.137 | 0.5 | air |  |
| 3 | 37.749 | 7 | 1.5168 / 64.1 | element 2 |
| 4 | -228.729 | d4 | air |  |
| 5 | -42.349 | 1.5 | 1.66755 / 42 | element 3 |
| 6 | 32.372 | 3 | 1.7552 / 27.6 | element 4 |
| 7 | -105.299 | d7 | air |  |
| 8 | -300.511 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 68.734 | d9 | air |  |
| 10 | 474.746 | 3 | 1.58267 / 46.4 | element 6 |
| 11 | -35.274 | 0.5 | air |  |
| 12 | 45.251 | 4.5 | 1.56384 / 60.7 | element 7 |
| 13 | -32.297 | 1.7 | 1.80458 / 25.5 | element 8 |
| 14 | -242.346 | d14 | air |  |
| 15 | infinity | 4 | 1.7847 / 26.1 | element 9 |
| 16 | -24.282 | 1.5 | 1.67163 / 38.8 | element 10 |
| 17 | 28.801 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.6047 | mm | 0.162 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.50817 | mm | 0.25 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.7533 | mm | 0.311 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it is in the fourth lens group. It does not say at what distance, so surface 10 next to it
  is used.

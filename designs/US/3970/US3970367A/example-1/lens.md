# Zoom lens, 15 elements, 85 to 300.068 mm, f/4.5

- lens: US3970367A/example-1
- source: US3970367A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85 to 300.068
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 85 to 300.068 mm at f/4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 85 | 4.5 | not given | 2.86247 | 81.89916 | 10 | 103.844094 |
| 2 | 232.83318 | 4.5 | not given | 55.0739 | 16.08578 | 23.60195 | 103.837793 |
| 3 | 300.06782 | 4.5 | not given | 82.86247 | 1.89916 | 10 | 103.8441 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 851.29 | 3 | 1.71736 / 29.51 | element 1 |
| 2 | 134.7 | 8.4 | 1.58913 / 61.11 | element 2 |
| 3 | -268.54 | 0.1 | air |  |
| 4 | 113.92 | 5.13 | 1.58913 / 61.11 | element 3 |
| 5 | 333.4378 | d5 | air |  |
| 6 | -6363.2 | 1.5 | 1.713 / 53.98 | element 4 |
| 7 | 69.346 | 5.5 | air |  |
| 8 | -84.582 | 1.5 | 1.713 / 53.98 | element 5 |
| 9 | 68.95 | 3.85 | 1.80518 / 25.43 | element 6 |
| 10 | -862.78373 | d10 | air |  |
| 11 | 148.55 | 4.79 | 1.58913 / 61.11 | element 7 |
| 12 | -100.85 | 0.1 | air |  |
| 13 | 121.4 | 3.61 | 1.58913 / 61.11 | element 8 |
| 14 | -325.41 | 0.1 | air |  |
| 15 | 130.43 | 5.93 | 1.58913 / 61.11 | element 9 |
| 16 | -81.763 | 3 | 1.80518 / 25.43 | element 10 |
| 17 | 434.73656 | d17 | air |  |
| 18 | -76.892 | 4.22 | 1.5927 / 35.29 | element 11 |
| 19 | -27.911 | 1.4 | 1.63854 / 55.38 | element 12 |
| 20 | -2572.2 | 4.99 | air |  |
| 21 | 23.328 | 4.66 | 1.58913 / 61.11 | element 13 |
| 22 | 37.162 | 2.27 | air |  |
| 23 | 109 | 1.6 | 1.67003 / 47.25 | element 14 |
| 24 | 25.256 | 5.72 | air |  |
| 25 | -134.89 | 3.5 | 1.51633 / 64.15 | element 15 |
| 26 | -35.31517 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 232.83318 | mm | 0.931 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 300.06782 | mm | 1.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it stands still, just in front of or immediately behind the fourth lens
  group, which begins with surface 18.

# Zoom lens, 9 elements, 100 to 190.975 mm, f/3.5

- lens: US4169660A/embodiment-1
- source: US4169660A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.975
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 100 to 190.975 mm at f/3.5, with a half field of
31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 91.3324 | 121.034432 |
| 2 | 137.404 | 3.5 | not given | 39.3014 | 146.855142 |
| 3 | 190.975 | 3.5 | not given | 0.2804 | 183.845257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.515 | 22.8 | 1.60311 / 60.7 | element 1 |
| 2 | -1136.472 | 1.9 | air |  |
| 3 | 6006.076 | 4.2 | 1.6968 / 55.6 | element 2 |
| 4 | 66.208 | 18.9 | air |  |
| 5 | 638.292 | 4.2 | 1.713 / 53.9 | element 3 |
| 6 | 157.237 | 15.8 | air |  |
| 7 | 102.236 | 10.8 | 1.74077 / 27.7 | element 4 |
| 8 | 198.108 | d8 | air |  |
| 9 | 183.442 | 12.5 | 1.52 / 70.1 | element 5 |
| 10 | -619.365 | 0.3 | air |  |
| 11 | 81.072 | 13.6 | 1.52 / 70.1 | element 6 |
| 12 | 919.732 | 0.3 | air |  |
| 13 | 56.898 | 12.5 | 1.52 / 70.1 | element 7 |
| 14 | 97.45 | 10.8 | air |  |
| 15 | 1417.995 | 4.2 | 1.80518 / 25.5 | element 8 |
| 16 | 49.4 | 14.4 | air |  |
| 17 | 193.094 | 10.5 | 1.64831 / 33.8 | element 9 |
| 18 | -126.146 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 137.404 | mm | 0.55 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 190.975 | mm | 0.764 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 121.0703 | mm | 0.484 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 146.391 | mm | 0.586 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 183.869 | mm | 0.735 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 31 degrees for the shortest focal length, for Embodiments 1 to 6, 13 and 14
  together. The 37 degrees belong to Embodiments 7 to 12.
- Field: the text gives 31 degrees for the shortest focal length, for Embodiments 1 to 6, 13 and 14
  together. The 37 degrees belong to Embodiments 7 to 12.

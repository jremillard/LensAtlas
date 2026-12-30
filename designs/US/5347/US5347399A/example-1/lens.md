# Zoom lens, 12 elements, 103 to 290 mm, f/4.6 to 5.7

- lens: US5347399A/example-1
- source: US5347399A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290
- f_number: 4.6 to 5.7
- half_field_deg: 11.9 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103 to 290 mm at f/4.6 to 5.7, with a
half field of 11.9 to 4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 |
|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.9 | 3 | 44.28 | 48.85301 |
| 2 | 180 | 4.9 | 6.7 | 18.65 | 23.75 | 53.746298 |
| 3 | 290 | 5.7 | 4.2 | 24.68 | 2.97 | 68.493658 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.8 | 7.65 | 1.51633 / 64.1 | element 1 |
| 2 | -206.849 | 0.2 | air |  |
| 3 | 96.9 | 7.4 | 1.48749 / 70.2 | element 2 |
| 4 | -148 | 2.5 | 1.80518 / 25.4 | element 3 |
| 5 | 872.5 | d5 | air |  |
| 6 | 624.975 | 5.25 | 1.80518 / 25.4 | element 4 |
| 7 | -42.418 | 1.5 | 1.6968 / 55.5 | element 5 |
| 8 | 55.71 | 4.46 | air |  |
| 9 | -49.497 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 186.723 | d10 | air |  |
| 11 | 61.254 | 5 | 1.60311 / 60.7 | element 7 |
| 12 | -120 | 0.2 | air |  |
| 13 | 41.721 | 6.3 | 1.48749 / 70.2 | element 8 |
| 14 | -73.562 | 1.5 | 1.80518 / 25.4 | element 9 |
| 15 | 257.881 | 45.96 | air |  |
| 16 | 46.58 | 2.9 | 1.53172 / 48.9 | element 10 |
| 17 | 340.8 | 1.99 | air |  |
| 18 | -31.819 | 1.5 | 1.8061 / 40.9 | element 11 |
| 19 | 31.819 | 5 | 1.76182 / 26.5 | element 12 |
| 20 | -118.5 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 48.85 | mm | 0.195 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.73 | mm | 0.215 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.48 | mm | 0.274 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

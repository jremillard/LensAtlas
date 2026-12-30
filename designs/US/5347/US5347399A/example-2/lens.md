# Zoom lens, 12 elements, 103.01 to 290 mm, f/4.6 to 5.7

- lens: US5347399A/example-2
- source: US5347399A
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.01 to 290
- f_number: 4.6 to 5.7
- half_field_deg: 11.8 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 103.01 to 290 mm at f/4.6 to 5.7, with a
half field of 11.8 to 4.2 degrees. The table gives 3 positions.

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
| 1 | 103.01 | 4.6 | 11.8 | 3 | 42.61 | 50.017973 |
| 2 | 180 | 4.9 | 6.7 | 16.85 | 23.08 | 55.715953 |
| 3 | 290 | 5.7 | 4.2 | 22.5 | 3 | 70.214833 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.429 | 7.53 | 1.58913 / 61.2 | element 1 |
| 2 | -227.793 | 0.2 | air |  |
| 3 | 88.881 | 8.05 | 1.48749 / 70.2 | element 2 |
| 4 | -155.392 | 2.5 | 1.80518 / 25.4 | element 3 |
| 5 | 387.921 | d5 | air |  |
| 6 | 303.035 | 6.86 | 1.80518 / 25.4 | element 4 |
| 7 | -45.166 | 1.5 | 1.6968 / 55.5 | element 5 |
| 8 | 45.166 | 4.64 | air |  |
| 9 | -45.166 | 1.5 | 1.7725 / 49.6 | element 6 |
| 10 | 231.781 | d10 | air |  |
| 11 | 67.813 | 4.55 | 1.62299 / 58.1 | element 7 |
| 12 | -121.199 | 0.2 | air |  |
| 13 | 40.705 | 5.96 | 1.48749 / 70.2 | element 8 |
| 14 | -79.36 | 1.5 | 1.80518 / 25.4 | element 9 |
| 15 | 259.905 | 46.55 | air |  |
| 16 | 43.799 | 3.19 | 1.51742 / 52.4 | element 10 |
| 17 | 861.507 | 1.86 | air |  |
| 18 | -34.528 | 1.5 | 1.7725 / 49.6 | element 11 |
| 19 | 34.528 | 4.81 | 1.68893 / 31.1 | element 12 |
| 20 | -130.016 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.01 | mm | 0.412 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 49.99 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 180 | mm | 0.72 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.66 | mm | 0.223 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.09 | mm | 0.28 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

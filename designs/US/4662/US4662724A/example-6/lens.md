# Zoom lens, 15 elements, 60.4 to 209.7 mm, f/3.5 to 4.6

- lens: US4662724A/example-6
- source: US4662724A
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60.4 to 209.7
- f_number: 3.5 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Telephoto zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 60.4 to 209.7 mm at f/3.5 to 4.6. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 60.4 | 3.5 | not given | 1.23 | 25.8 | 1.42 | 34.217507 |
| 2 | 112.6 | 4.1 | not given | 24.85 | 14.78 | 0.62 | 46.035167 |
| 3 | 209.7 | 4.6 | not given | 43.42 | 0.2 | 7.61 | 53.583004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.568 | 1.47 | 1.80368 / 33.8 | element 1 |
| 2 | 57.615 | 7.33 | 1.5168 / 64.1 | element 2 |
| 3 | -1413.023 | 0.17 | air |  |
| 4 | 72.986 | 6.39 | 1.5168 / 64.1 | element 3 |
| 5 | -280.307 | d5 | air |  |
| 6 | -399.928 | 1.99 | 1.59507 / 35.5 | element 4 |
| 7 | -71.893 | 0.78 | 1.80411 / 46.4 | element 5 |
| 8 | 42.14 | 4.66 | air |  |
| 9 | -32.681 | 0.78 | 1.58913 / 61.2 | element 6 |
| 10 | 53.953 | 3.62 | 1.86074 / 23 | element 7 |
| 11 | -372.244 | d11 | air |  |
| 12 | 132.871 | 3.37 | 1.67025 / 57.6 | element 8 |
| 13 | -121.027 | 0.86 | air |  |
| 14 | 87.297 | 5.78 | 1.5186 / 70.1 | element 9 |
| 15 | -42.627 | 0.78 | 1.80368 / 33.8 | element 10 |
| 16 | -238.453 | d16 | air |  |
| 17 | 49.071 | 4.06 | 1.6968 / 55.6 | element 11 |
| 18 | -455.672 | 3.37 | air |  |
| 19 | -355.293 | 3.02 | 1.5186 / 70.1 | element 12 |
| 20 | -64.065 | 1.21 | air |  |
| 21 | -63.266 | 1.38 | 1.7847 / 26.1 | element 13 |
| 22 | -287.768 | 39.86 | air |  |
| 23 | -19.694 | 1.99 | 1.713 / 54 | element 14 |
| 24 | -38.656 | 0.09 | air |  |
| 25 | 154.955 | 2.42 | 1.64831 / 33.8 | element 15 |
| 26 | -110.666 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60.4 | mm | 0.242 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.25 | mm | 0.137 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 112.6 | mm | 0.45 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.07 | mm | 0.184 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 209.7 | mm | 0.839 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.66 | mm | 0.215 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

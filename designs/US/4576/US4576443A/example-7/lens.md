# Zoom lens, 15 elements, 28.8 to 87.5 mm, f/4.1

- lens: US4576443A/example-7
- source: US4576443A
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 87.5
- f_number: 4.1
- half_field_deg: 38.6 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens with high variable
power ratio including wide-angle capability". It has 15 elements with spherical surfaces only. The
focal length is 28.8 to 87.5 mm at f/4.1, with a half field of 38.6 to 13.6 degrees. The table gives
2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 38.6 | 1.25 | 18.21 | 6.64 | 37.026431 |
| 2 | 87.5 | 4.1 | 13.6 | 24.47 | 1.29 | 0.34 | 58.536255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.817 | 2.5 | 1.80518 / 25.4 | element 1 |
| 2 | 70.839 | 8.3 | 1.6968 / 55.5 | element 2 |
| 3 | -1432.462 | 0.1 | air |  |
| 4 | 49.303 | 5.9 | 1.7725 / 49.6 | element 3 |
| 5 | 159.668 | d5 | air |  |
| 6 | 305.904 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 20.346 | 3 | air |  |
| 8 | 54.502 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 22.226 | 4.97 | air |  |
| 10 | -47.744 | 1.3 | 1.804 / 46.6 | element 6 |
| 11 | 43.753 | 0.15 | air |  |
| 12 | 32.633 | 3.8 | 1.80518 / 25.4 | element 7 |
| 13 | -64.889 | d13 | air |  |
| 14 | 32.019 | 2.7 | 1.6968 / 55.5 | element 8 |
| 15 | 225.209 | d15 | air |  |
| 16 | 23.217 | 3.5 | 1.804 / 46.6 | element 9 |
| 17 | 80.169 | 2.1 | air |  |
| 18 | -59.197 | 1.35 | 1.80518 / 25.4 | element 10 |
| 19 | 64.327 | 3.39 | air |  |
| 20 | 42.686 | 1.25 | 1.8061 / 40.9 | element 11 |
| 21 | 16.544 | 6 | 1.48749 / 70.1 | element 12 |
| 22 | -33.564 | 4.97 | air |  |
| 23 | -317.279 | 3.5 | 1.58913 / 61 | element 13 |
| 24 | -41.286 | 3.29 | air |  |
| 25 | -17.272 | 2 | 1.83481 / 42.7 | element 14 |
| 26 | -24.845 | 0.1 | air |  |
| 27 | -84.627 | 3 | 1.58913 / 61 | element 15 |
| 28 | -51.35 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.02 | mm | 0.148 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 87.5 | mm | 0.35 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.02 | mm | 0.148 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 58.5363). The
  patent means something else, or the number was misread.

# Zoom lens, 15 elements, 36 to 102 mm, f/3.6

- lens: US4576443A/example-1
- source: US4576443A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.6
- half_field_deg: 32.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens with high variable
power ratio including wide-angle capability". It has 15 elements with spherical surfaces only. The
focal length is 36 to 102 mm at f/3.6, with a half field of 32.6 to 11.7 degrees. The table gives 2
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d28 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 32.6 | 1.25 | 27.26 | 38.317551 |
| 2 | 102 | 3.6 | 11.7 | 25.09 | 3.42 | 47.942027 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.143 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 41.886 | 8.85 | 1.6968 / 55.5 | element 2 |
| 3 | 229.732 | 0.1 | air |  |
| 4 | 62.19 | 5.3 | 1.757 / 47.9 | element 3 |
| 5 | 277.99 | d5 | air |  |
| 6 | 427.087 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 27.735 | 2.44 | air |  |
| 8 | 61.156 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 20.255 | 5.8 | air |  |
| 10 | -44.13 | 1.3 | 1.6968 / 55.5 | element 6 |
| 11 | 230.412 | 0.1 | air |  |
| 12 | 41.403 | 3.3 | 1.80518 / 25.4 | element 7 |
| 13 | -118.528 | d13 | air |  |
| 14 | 33.559 | 3.25 | 1.8061 / 40.9 | element 8 |
| 15 | 268.636 | 0.1 | air |  |
| 16 | 24.53 | 3.25 | 1.757 / 47.9 | element 9 |
| 17 | 66.6 | 2 | air |  |
| 18 | -135.829 | 1.35 | 1.84666 / 23.9 | element 10 |
| 19 | 44.567 | 4.5 | air |  |
| 20 | 54.864 | 1.25 | 1.8061 / 40.9 | element 11 |
| 21 | 17.408 | 5.5 | 1.48749 / 70.1 | element 12 |
| 22 | -50.704 | 5.54 | air |  |
| 23 | -127.75 | 3.9 | 1.65844 / 50.9 | element 13 |
| 24 | -23.984 | 4.05 | air |  |
| 25 | -17.421 | 1.7 | 1.8061 / 40.9 | element 14 |
| 26 | -65.919 | 0.1 | air |  |
| 27 | 71.111 | 3.5 | 1.697 / 48.5 | element 15 |
| 28 | -186.041 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.32 | mm | 0.153 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 102 | mm | 0.408 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.32 | mm | 0.153 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 47.942). The
  patent means something else, or the number was misread.

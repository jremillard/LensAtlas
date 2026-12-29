# Camera lens, 9 elements, 100 mm, f/2

- lens: US4566764A/example-1
- source: US4566764A
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 41.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 365.18 | 13.766 | 1.60311 / 60.7 | element 1 |
| 2 | 2690.575 | 0.814 | air |  |
| 3 | 159.523 | 6.509 | 1.62004 / 36.3 | element 2 |
| 4 | 58.779 | 26.263 | air |  |
| 5 | 229.911 | 11.187 | 1.48749 / 70.1 | element 3 |
| 6 | 64.315 | 41.449 | air |  |
| 7 | 148.645 | 14.238 | 1.80518 / 25.4 | element 4 |
| 8 | -974.563 | 24.253 | air |  |
| 9 | 467.82 | 33.622 | 1.8061 / 40.9 | element 5 |
| 10 | -119.192 | 0.814 | air |  |
| 11 | -214.961 | 20.108 | 1.48749 / 70.1 | element 6 |
| 12 | -69.319 | 6.102 | 1.80518 / 25.4 | element 7 |
| 13 | 156.862 | 8.01 | air |  |
| 14 | -585.792 | 12.436 | 1.691 / 54.8 | element 8 |
| 15 | -105.443 | 0.814 | air |  |
| 16 | 820.67 | 13.018 | 1.691 / 54.8 | element 9 |
| 17 | -182.905 | 151.395255 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.51 | mm | 0.05 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 151.395). The
  patent means something else, or the number was misread.

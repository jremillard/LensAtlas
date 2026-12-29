# Zoom lens, 8 elements, 28.9 to 77.6 mm, f/3.7 to 4.9

- lens: US5331464A/example-2
- source: US5331464A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 77.6
- f_number: 3.7 to 4.9
- half_field_deg: 38.5 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 28.9 to 77.6 mm at f/3.7 to 4.9, with a
half field of 38.5 to 15.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.7 | 38.5 | 47.38 | 43.996717 |
| 2 | 52 | 4.6 | 22.7 | 16.12 | 62.902413 |
| 3 | 77.6 | 4.9 | 15.5 | 3.22 | 83.856175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.353 | 3.45 | 1.66755 / 41.9 | element 1 |
| 2 | -437.002 | 0.15 | air |  |
| 3 | 135.689 | 1.93 | 1.834 / 37.2 | element 2 |
| 4 | 24.315 | 7.18 | air |  |
| 5 | 472.971 | 1.6 | 1.7725 / 49.6 | element 3 |
| 6 | 43.829 | 3.02 | air |  |
| 7 | 38.031 | 4.91 | 1.80518 / 25.4 | element 4 |
| 8 | 224.796 | d8 | air |  |
| 9 | 45.404 | 4.18 | 1.72 / 46 | element 5 |
| 10 | -116.446 | 0.1 | air |  |
| 11 | 20.504 | 5.02 | 1.51821 / 65 | element 6 |
| 12 | 108.596 | 0.95 | air |  |
| 13 | -220.216 | 8.59 | 1.80518 / 25.4 | element 7 |
| 14 | 18.632 | 3.3 | air |  |
| 15 | 151.515 | 3.19 | 1.57501 / 41.5 | element 8 |
| 16 | -35.208 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.47 | mm | 0.174 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 52 | mm | 0.208 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.47 | mm | 0.174 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.47 | mm | 0.174 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 43.9967),
  `bf_2` (calculated 62.9024), `bf_3` (calculated 83.8562). The patent means something else, or the
  number was misread.

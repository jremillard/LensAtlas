# Zoom lens, 14 elements, 36.01 to 102 mm, f/4.1 to 5.7

- lens: US4917482A/example-2
- source: US4917482A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.01 to 102
- f_number: 4.1 to 5.7
- half_field_deg: 32.3 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens system capable
of high zoom ratio and having coverage of a wide visual field". It has 14 elements with spherical
surfaces only. The focal length is 36.01 to 102 mm at f/4.1 to 5.7, with a half field of 32.3 to
11.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 36.01 | 4.1 | 32.3 | 1.15 | 16.49 | 8.472 | 37.76965 |
| 2 | 50 | not given | not given | 5.081 | 9.578 | 12.45 | 42.11117 |
| 3 | 85 | not given | not given | 12.832 | 3.435 | 14.935 | 48.33664 |
| 4 | 102 | 5.7 | 11.7 | 17.215 | 2.5 | 9 | 57.14269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.441 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 29.89 | 6.615 | 1.62041 / 60.3 | element 2 |
| 3 | 76.291 | 0.1 | air |  |
| 4 | 37.837 | 5.086 | 1.60311 / 60.7 | element 3 |
| 5 | 207.595 | d5 | air |  |
| 6 | 63.413 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 15.586 | 4.478 | air |  |
| 8 | -39.259 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 20.976 | 3.073 | air |  |
| 10 | 28.299 | 2.507 | 1.80518 / 25.4 | element 6 |
| 11 | 1922.312 | d11 | air |  |
| 12 | 60.074 | 1.941 | 1.834 / 37.2 | element 7 |
| 13 | -138.475 | 0.1 | air |  |
| 14 | 21.836 | 2.6 | 1.7725 / 49.6 | element 8 |
| 15 | 164.256 | 0.461 | air |  |
| 16 | -131.039 | 1.1 | 1.80518 / 25.4 | element 9 |
| 17 | 57.905 | 5.5 | air |  |
| 18 | 102.847 | 1.2 | 1.834 / 37.2 | element 10 |
| 19 | 13.921 | 4.341 | 1.48749 / 70.2 | element 11 |
| 20 | -36.612 | 0.166 | air |  |
| 21 | 300.282 | 2.1 | 1.54072 / 47.2 | element 12 |
| 22 | -39.912 | d22 | air |  |
| 23 | -159.701 | 1.3 | 1.8061 / 40.9 | element 13 |
| 24 | 28.889 | 0.611 | air |  |
| 25 | 28.104 | 3.664 | 1.58144 / 40.7 | element 14 |
| 26 | -321.541 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 102 | mm | 0.408 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.77 | mm | 0.151 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.02 | mm | 0.16 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.34 | mm | 0.193 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 57.15 | mm | 0.229 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 52.4755),
  `bf_2` (calculated 42.1112). The patent prints spaces for this position that do not give them.

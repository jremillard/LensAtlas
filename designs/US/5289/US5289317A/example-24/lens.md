# Zoom lens, 11 elements, 30.53 to 141.21 mm, f/3.5 to 8.5

- lens: US5289317A/example-24
- source: US5289317A
- example: Example 24, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.53 to 141.21
- f_number: 3.5 to 8.5
- half_field_deg: 35.35 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 30.53 to 141.21 mm at f/3.5 to 8.5, with a half field
of 35.35 to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 30.53 | 3.5 | 35.35 | 31.64 | 10.59 | 8.173509 |
| 2 | 76.89 | not given | not given | 9.25 | 5.34 | 39.681495 |
| 3 | 141.21 | 8.5 | 8.7 | 2.02 | 2.98 | 81.491213 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.11 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 29.54 | 1 | air |  |
| 3 | 30.97 | 4 | 1.75604 / 25 | element 2 |
| 4 | 257 | d4 | air |  |
| 5 | 3938.61 | 2.73 | 1.497 / 81.6 | element 3 |
| 6 | -48.78 | 0.16 | air |  |
| 7 | 37.29 | 3.21 | 1.51742 / 52.4 | element 4 |
| 8 | -43.14 | 1.07 | 1.84666 / 23.9 | element 5 |
| 9 | -319.08 | 0.16 | air |  |
| 10 | 14.79 | 3.78 | 1.617 / 62.8 | element 6 |
| 11 | 58.58 | 2.63 | air |  |
| 12 | infinity | 0.72 | air | stop |
| 13 | -166.77 | 1.98 | 1.834 / 37.2 | element 7 |
| 14 | 14.41 | 1.25 | air |  |
| 15 | 26.49 | 2.73 | 1.62045 / 38.1 | element 8 |
| 16 | -37.73 | d16 | air |  |
| 17 | -52.47 | 3 | 1.5927 / 35.3 | element 9 |
| 18 | -18.1 | 2.44 | air |  |
| 19 | -17.55 | 1.2 | 1.72916 / 54.7 | element 10 |
| 20 | -61.72 | 5.26 | air |  |
| 21 | -15.45 | 1.2 | 1.48749 / 70.2 | element 11 |
| 22 | -35.11 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.53 | mm | 0.122 | printed | lens table of Example 24 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 24 in text.md |
| f_2 | focal length | position 2 | 76.89 | mm | 0.308 | printed | lens table of Example 24 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.57 | mm | 0.158 | printed | lens table of Example 24 in text.md |
| f_3 | focal length | position 3 | 141.21 | mm | 0.565 | printed | lens table of Example 24 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.2 | mm | 0.325 | printed | lens table of Example 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 8.17351). The
  patent means something else, or the number was misread.

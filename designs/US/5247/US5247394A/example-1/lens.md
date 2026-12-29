# Reproduction lens, 8 elements, 82.6 to 81.45 mm, f/5.21 to 5.14

- lens: US5247394A/example-1
- source: US5247394A
- example: Example 1, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.6 to 81.45
- f_number: 5.21 to 5.14
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Reading zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 82.6 to 81.45 mm at f/5.21 to 5.14. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 82.6 | 5.21 | not given | 12.236 | 31.99014 |
| 2 | 82.02 | 5.18 | not given | 10.169 | 33.801504 |
| 3 | 81.45 | 5.14 | not given | 8.11 | 35.580757 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.414 | 5 | 1.67003 / 47.3 | element 1 |
| 2 | 1072.816 | 0.475 | air |  |
| 3 | 25.215 | 8.418 | 1.72916 / 54.7 | element 2 |
| 4 | 42.346 | 3.708 | 1.72825 / 28.5 | element 3 |
| 5 | 19.441 | 24.339 | air |  |
| 6 | -15.057 | 2 | 1.64769 / 33.8 | element 4 |
| 7 | -41.046 | 4.422 | 1.744 / 44.8 | element 5 |
| 8 | -19.603 | 0.1 | air |  |
| 9 | 1727.175 | 4 | 1.58313 / 59.4 | element 6 |
| 10 | -65.135 | d10 | air |  |
| 11 | -216.331 | 2.5 | 1.76182 / 26.6 | element 7 |
| 12 | 89.267 | 2.784 | air |  |
| 13 | 99.749 | 7 | 1.7495 / 35.3 | element 8 |
| 14 | -99.749 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.6 | mm | 0.33 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.05 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 82.02 | mm | 0.328 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.53 | mm | 0.194 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 81.45 | mm | 0.326 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.32 | mm | 0.189 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 31.9901),
  `bf_2` (calculated 33.8015), `bf_3` (calculated 35.5808). The patent means something else, or the
  number was misread.

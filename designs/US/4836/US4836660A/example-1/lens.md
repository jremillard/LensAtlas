# Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.8

- lens: US4836660A/example-1
- source: US4836660A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.8
- half_field_deg: 30.6 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for compact
camera". It has 7 elements and one aspheric surface. The focal length is 36 to 68 mm at f/3.6 to
6.8, with a half field of 30.6 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.6 | 12.21 | 10.99911 |
| 2 | 50 | 5 | 23.4 | 7.16 | 25.287075 |
| 3 | 68 | 6.8 | 17.8 | 3.72 | 43.676246 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.75 | 1.74 | 1.744 / 44.7 | element 1 |
| 2 | 62.544 | 2.36 | air |  |
| 3 | -21.448 | 1.3 | 1.83481 / 42.7 | element 2 |
| 4 | -44.072 | 0.42 | air |  |
| 5 | -22.555 | 5.77 | 1.7725 / 49.6 | element 3 |
| 6 | -20.68 | 2.4 | air |  |
| 7 | 25.825 | 3.99 | 1.51742 / 52.4 | element 4 |
| 8 | -11.078 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -19.581 | d9 | air |  |
| 10 | -40.17 | 3.63 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -19.365 | 3.22 | air |  |
| 12 | -11.042 | 1.2 | 1.883 / 40.8 | element 7 |
| 13 | -58.26 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.2394E-05 | 1.9076E-07 | 5.884E-11 | 2.1226E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.59 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.66 | mm | 0.175 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 25.2871). The
  printed 25.59 is probably a misprint for 25.29.

# Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9

- lens: US4906077A/example-2
- source: US4906077A
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.9
- half_field_deg: 30.6 to 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in a
compact camera". It has 7 elements and one aspheric surface. The focal length is 36 to 68 mm at
f/3.6 to 6.9, with a half field of 30.6 to 17.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.6 | 11.335 | 10.193859 |
| 2 | 50 | 5.1 | 23.4 | 6.659 | 24.013212 |
| 3 | 68 | 6.9 | 17.8 | 3.46 | 41.904988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.849 | 1.678 | 1.58547 / 29.9 | element 1 |
| 2 | 29.005 | 1.952 | air | asphere |
| 3 | -23.443 | 6.004 | 1.80518 / 25.4 | element 2 |
| 4 | -32.772 | 4.094 | air |  |
| 5 | 38.31 | 4.281 | 1.58875 / 51.2 | element 3 |
| 6 | -10.217 | 1.581 | 1.80518 / 25.4 | element 4 |
| 7 | -17.178 | d7 | air |  |
| 8 | -56.398 | 3.034 | 1.80518 / 25.4 | element 5 |
| 9 | -17.807 | 2.216 | air |  |
| 10 | -14.509 | 1.35 | 1.834 / 37.2 | element 6 |
| 11 | -70.942 | 2.329 | air |  |
| 12 | -17.954 | 1.4 | 1.834 / 37.2 | element 7 |
| 13 | -52.327 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.3505483E-05 | -6.3119745E-08 | 9.2651621E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.19 | mm | 0.0408 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.01 | mm | 0.096 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.6 | mm | 0.166 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 41.905). The
  printed 41.6 is probably a misprint of 41.9.

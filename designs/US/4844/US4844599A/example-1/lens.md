# Zoom lens, 9 elements, 36 to 68 mm, f/2.8 to 3.6

- lens: US4844599A/example-1
- source: US4844599A
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 2.8 to 3.6
- half_field_deg: 32 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact and high-speed
wide-angle zoom lens system". It has 9 elements and one aspheric surface. The focal length is 36 to
68 mm at f/2.8 to 3.6, with a half field of 32 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36 | 2.8 | 32 | 41 | 1 | 37.849185 |
| 2 | 50 | 3.2 | 23.3 | 17.67 | 8.34 | 37.905204 |
| 3 | 68 | 3.6 | 17.4 | 1.8 | 17.77 | 37.996138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.093 | 1.8 | 1.79952 / 42.2 | element 1 |
| 2 | 25.618 | 8.85 | air |  |
| 3 | 2872.647 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 128.742 | 0.1 | air |  |
| 5 | 34.091 | 4.52 | 1.80518 / 25.4 | element 3 |
| 6 | 58.975 | 0.2 | 1.58921 / 41.1 | element 4 |
| 7 | 58.975 | d7 | air | asphere |
| 8 | 36.49 | 3.73 | 1.7725 / 49.6 | element 5 |
| 9 | -293.149 | 2.7 | air |  |
| 10 | 25.382 | 3.66 | 1.7725 / 49.6 | element 6 |
| 11 | 189.788 | 0.69 | air |  |
| 12 | -160.084 | 6.87 | 1.80518 / 25.4 | element 7 |
| 13 | 17.72 | 6.02 | air |  |
| 14 | 987.761 | 2.58 | 1.62588 / 35.7 | element 8 |
| 15 | -36.915 | d15 | air |  |
| 16 | -180.493 | 1.5 | 1.58913 / 61 | element 9 |
| 17 | -434.076 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.0317E-06 | -2.2632E-09 | 1.2723E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.73 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.73 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.5 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.73 | mm | 0.151 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 37.9052),
  `bf_3` (calculated 37.9961). The printed 37.73 is one number for all positions.
- Stop: the text says that it is between the second and the third lens group, in front of surface
  16, and moves on its own when zooming. Its place is not printed.

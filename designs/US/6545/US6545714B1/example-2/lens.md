# Zoom lens, 7 elements, 9.04 to 26.93 mm, f/2.8 to 4.2

- lens: US6545714B1/example-2
- source: US6545714B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.04 to 26.93
- f_number: 2.8 to 4.2
- half_field_deg: 30.27 to 11.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Image pickup apparatus". It has 7 elements
and 2 aspheric surfaces. The focal length is 9.04 to 26.93 mm at f/2.8 to 4.2, with a half field of
30.27 to 11.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.04 | 2.8 | 30.275 | 1.1531 | 19.6098 | 13.4153 | 2.4188 | 2 | 14.92112 |
| 2 | 15.61 | 3 | 19.31 | 10.2583 | 7.4221 | 9.2369 | 3.9308 | 4 | 15.916316 |
| 3 | 26.93 | 4.2 | 11.365 | 21.9662 | 2.5 | 2 | 8.618 | 14.2771 | 8.882042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.1141 | 4.7904 | 1.49216 / 57.5 | element 1 |
| 2 | -664.4147 | d2 | air |  |
| 3 | 32.3483 | 1.6 | 1.49216 / 57.5 | element 2 |
| 4 | 10.4358 | 8.7931 | air |  |
| 5 | -24.1092 | 2 | 1.49216 / 57.5 | element 3 |
| 6 | 20.2995 | 1.4357 | air |  |
| 7 | 17.0475 | 2 | 1.58423 / 30.49 | element 4 |
| 8 | 41.4263 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.5729 | 5.4175 | 1.49216 / 57.5 | element 5, asphere |
| 11 | -16.694 | 0.15 | air |  |
| 12 | -29.1412 | 0.98 | 1.58423 / 30.49 | element 6 |
| 13 | 9.3322 | d13 | air |  |
| 14 | 14.542 | 3.5252 | 1.49216 / 57.5 | element 7, asphere |
| 15 | -22.7125 | d15 | air |  |
| 16 | infinity | 0.8 | 1.48749 / 70.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.7594E-04 | -1.5213E-06 | -1.7058E-08 | -1.5577E-10 |
| 14 | 0 | -1.0902E-04 | 5.7701E-08 | -1.0359E-10 | 6.0403E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.04 | mm | 0.0362 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.9208 | mm | 0.0597 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.61 | mm | 0.0624 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.9208 | mm | 0.0597 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 26.93 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.9208 | mm | 0.0597 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 15.9163),
  `bf_3` (calculated 8.88204). The patent means something else, or the number was misread.

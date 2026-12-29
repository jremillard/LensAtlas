# Zoom lens, 8 elements, 36.1 to 68 mm, f/3.9 to 7.4

- lens: US5353162A/example-1
- source: US5353162A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 3.9 to 7.4
- half_field_deg: 30.3 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 36.1 to 68 mm at f/3.9 to 7.4, with a half
field of 30.3 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.1 | 3.9 | 30.3 | 6.68 | 11.238627 |
| 2 | 50 | 5.4 | 23.2 | 3.96 | 22.905472 |
| 3 | 68 | 7.4 | 17.6 | 2.09 | 38.022433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.875 | 1.65 | 1.73077 / 40.5 | element 1 |
| 2 | 26.528 | 1.61 | air | asphere |
| 3 | -16.859 | 1.2 | 1.76182 / 26.5 | element 2 |
| 4 | -55.664 | 2.95 | air |  |
| 5 | 230.952 | 2.23 | 1.57501 / 41.5 | element 3 |
| 6 | -21.621 | 0.1 | air |  |
| 7 | 47.987 | 3.5 | 1.58144 / 40.8 | element 4 |
| 8 | -9.78 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | -16.621 | d9 | air |  |
| 10 | -32.315 | 2.45 | 1.80518 / 25.4 | element 6 |
| 11 | -15.515 | 1.98 | air |  |
| 12 | -15.874 | 1.35 | 1.834 / 37.2 | element 7 |
| 13 | -92.008 | 3.02 | air |  |
| 14 | -10.988 | 1.43 | 1.834 / 37.2 | element 8 |
| 15 | -27.147 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.2056853E-05 | -3.5678084E-08 | 1.8623107E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.95 | mm | 0.26 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.95 | mm | 0.26 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.95 | mm | 0.26 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 11.2386),
  `bf_2` (calculated 22.9055), `bf_3` (calculated 38.0224). The patent means something else, or the
  number was misread.

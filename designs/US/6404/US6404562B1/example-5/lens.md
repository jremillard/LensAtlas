# Zoom lens, 5 elements, 26.2 to 38.7 mm, f/6.6 to 9.8

- lens: US6404562B1/example-5
- source: US6404562B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.2 to 38.7
- f_number: 6.6 to 9.8
- half_field_deg: 33 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 26.2 to 38.7 mm at f/6.6 to 9.8, with a half field of 33 to 24
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 26.2 | 6.6 | 33 | 7.42 | 7.392294 |
| 2 | 31.8 | not given | not given | 4.84 | 13.936074 |
| 3 | 38.7 | 9.8 | 24 | 2.7 | 21.953327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -732.167 | 2.2 | 1.525 / 56 | element 1, asphere |
| 2 | -15.761 | 0.7 | air |  |
| 3 | -12.896 | 1.3 | 1.583 / 30 | element 2 |
| 4 | -41.519 | 2.2 | air | asphere |
| 5 | -44.449 | 2.9 | 1.51633 / 64.1 | element 3 |
| 6 | -8.028 | d6 | air |  |
| 7 | 751.029 | 1.5 | 1.497 / 56 | element 4, asphere |
| 8 | 100 | 4.2 | air | asphere |
| 9 | -6.9 | 1.5 | 1.497 / 56 | element 5 |
| 10 | -18 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0000000000095037 | -2.6238E-04 | 3.4544E-06 | 7.6603E-09 | -8.0922E-10 |
| 4 | -24.505 | -2.2812E-05 | 2.2459E-05 | -4.825E-07 | 1.0829E-08 |
| 7 | 0.0000000000021139 | -1.1103E-04 | 2.0763E-05 | -3.1092E-07 | 4.1011E-09 |
| 8 | 262.89 | -2.5268E-04 | 1.122E-05 | -1.1891E-07 | 2.442E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.2 | mm | 0.105 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.41 | mm | 0.0296 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 31.8 | mm | 0.127 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.41 | mm | 0.0296 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 38.7 | mm | 0.155 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.41 | mm | 0.0296 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 13.9361),
  `bf_3` (calculated 21.9533). The patent means something else, or the number was misread.

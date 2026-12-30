# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-3-lens-table-13
- source: US7301712B2
- example: Example 3 lens table 13, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -28.9244 | 1.4906 | 1.717 / 47.9 | element 1, asphere |
| 3 | -0.8215 | 0.1 | air | asphere |
| 4 | -7.1595 | 0.6 | 1.84666 / 23.8 | element 2, asphere |
| 5 | 0.9897 | 0.4137 | air | asphere |
| 6 | 3.7363 | 0.8851 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -5.0481 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 17.3876 | -1.3148E-01 | 1.8184E-01 | -7.5355E-01 | 5.6174E-01 |
| 3 | -3.7592 | -1.2454E-01 | 3.701E-03 | 8.2207E-04 | -5.9303E-03 |
| 4 | 0 | 4.8721E-02 | -6.8012E-02 | 3.9588E-02 | -4.4794E-03 |
| 5 | -7.7969 | 3.9472E-03 | 4.5689E-02 | -4.3324E-02 | 1.5076E-02 |
| 6 | 0 | -1.2224E-01 | 1.0558E-01 | -3.9962E-02 | 2.0606E-03 |
| 7 | -72.0657 | -3.5925E-02 | 1.8804E-02 | -4.8241E-04 | -1.9351E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 3 lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

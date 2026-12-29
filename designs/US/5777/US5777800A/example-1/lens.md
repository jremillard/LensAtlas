# Zoom lens, 6 elements, 39.2 to 106.9 mm, f/3.7 to 10.1

- lens: US5777800A/example-1
- source: US5777800A
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 106.9
- f_number: 3.7 to 10.1
- half_field_deg: 28.05 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 39.2 to 106.9 mm at f/3.7 to 10.1, with a half field of 28.05 to 11.4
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.2 | 3.7 | 28.05 | 14.65 | 7.358672 |
| 2 | 76.6 | 7.2 | 15.65 | 5.9 | 37.957218 |
| 3 | 106.9 | 10.1 | 11.4 | 3.3 | 62.702176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 108.116 | 0.6 | air |  |
| 3 | 36.668 | 2 | 1.583 / 30 | element 2, asphere |
| 4 | 35.932 | 7.8 | air | asphere |
| 5 | 40.523 | 2.2 | 1.8061 / 40.9 | element 3 |
| 6 | 16.433 | 4.21 | 1.56883 / 56.3 | element 4 |
| 7 | -16.446 | d7 | air |  |
| 8 | -213.813 | 3.4 | 1.497 / 56 | element 5, asphere |
| 9 | -89.621 | 7.4 | air | asphere |
| 10 | -11.399 | 1.5 | 1.713 / 53.9 | element 6 |
| 11 | -44.635 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 3.2171 | -5.8124E-05 | -5.7104E-08 | -1.6934E-09 | -8.8087E-12 | 0 |
| 4 | 2.4394 | 3.2749E-06 | 3.6948E-07 | -2.1545E-09 | 0 | 0 |
| 8 | -0.042308 | 3.2807E-05 | 3.1966E-07 | -2.9118E-10 | -5.8478E-11 | 7.9064E-13 |
| 9 | 0.059725 | -1.3729E-05 | -7.7802E-09 | -1.8881E-09 | -2.3113E-12 | 2.0371E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 76.6 | mm | 0.306 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.1 | mm | 0.152 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 106.9 | mm | 0.428 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63 | mm | 0.252 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 62.7022). The
  patent means something else, or the number was misread.

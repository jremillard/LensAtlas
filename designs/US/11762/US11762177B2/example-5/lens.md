# Zoom lens, 18 elements, 5.49 to 161.83 mm, f/1.65 to 4.94

- lens: US11762177B2/example-5
- source: US11762177B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.49 to 161.83
- f_number: 1.65 to 4.94
- half_field_deg: 30.26 to 1.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 5.49 to 161.83 mm at
f/1.65 to 4.94, with a half field of 30.26 to 1.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.49 | 1.65 | 30.26 | 1 | 41.98 | 14.69 | 2.5 | 2.85 | 6.51747 |
| 2 | 42.58 | 3 | 4.3 | 33.64 | 9.35 | 10.15 | 7.13 | 2.77 | 6.505738 |
| 3 | 161.83 | 4.94 | 1.13 | 40.8 | 2.18 | 1.4 | 2.51 | 16.14 | 6.462262 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.653 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 41.715 | 6.04 | 1.497 / 81.5 | element 2 |
| 3 | -225.58 | 0.15 | air |  |
| 4 | 44.4 | 5.27 | 1.497 / 81.5 | element 3 |
| 5 | -702.29 | 0.1 | air |  |
| 6 | 44.285 | 3.67 | 1.497 / 81.5 | element 4 |
| 7 | 137.49 | d7 | air |  |
| 8 | 75.853 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 9.195 | 3.42 | air |  |
| 10 | -138.937 | 0.6 | 1.804 / 46.5 | element 6 |
| 11 | 40.794 | 1.77 | air |  |
| 12 | -23.417 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | -964.114 | 0.35 | air |  |
| 14 | 30.262 | 2.66 | 1.95906 / 17.5 | element 8 |
| 15 | -137.832 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.469 | 5.09 | 1.497 / 81.5 | element 9 |
| 18 | 76.925 | 3.66 | air |  |
| 19 | 10.337 | 5.07 | 1.497 / 81.5 | element 10, asphere |
| 20 | -173.126 | 0.5 | air | asphere |
| 21 | -44.421 | 0.7 | 1.83481 / 42.7 | element 11 |
| 22 | 10.663 | 1 | air |  |
| 23 | 23.201 | 0.6 | 1.7725 / 49.6 | element 12 |
| 24 | 11.304 | 3.84 | 1.497 / 81.5 | element 13 |
| 25 | -32.779 | 0.15 | air |  |
| 26 | 11.288 | 3.21 | 1.497 / 81.5 | element 14 |
| 27 | -204.965 | d27 | air |  |
| 28 | 615.839 | 1.7 | 1.95906 / 17.5 | element 15 |
| 29 | -21.722 | 0.4 | 1.90525 / 35 | element 16 |
| 30 | 10.055 | d30 | air |  |
| 31 | 13.111 | 0.6 | 1.84666 / 23.8 | element 17 |
| 32 | 8.645 | 3.68 | 1.71999 / 50.2 | element 18 |
| 33 | -34.927 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -1.02642 | 9.20649E-05 | 4.07073E-07 | 3.54427E-09 |
| 20 | 0 | 1.10104E-04 | -2.47915E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.49 | mm | 0.022 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.54 | mm | 0.0262 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 42.58 | mm | 0.17 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.54 | mm | 0.0262 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 161.83 | mm | 0.647 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.54 | mm | 0.0809 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 6.50574). The
  patent means something else, or the number was misread.

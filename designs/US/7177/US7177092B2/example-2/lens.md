# Zoom lens, 11 elements, 7.28 to 34.8 mm, f/2.8 to 3.79

- lens: US7177092B2/example-2
- source: US7177092B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.28 to 34.8
- f_number: 2.8 to 3.79
- half_field_deg: 38 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Wide-angle, high-zoom-ratio zoom lens". It has
11 elements and 2 aspheric surfaces. The focal length is 7.28 to 34.8 mm at f/2.8 to 3.79, with a
half field of 38 to 8.8 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.28 | 2.8 | 38 | 1.2 | 25.04 | 1 | 2.95 | 2.28 |
| 2 | 16.1 | 3.34 | 18.8 | 17.92 | 10.3 | 1.88 | 4.75 | 5.52 |
| 3 | 34.8 | 3.79 | 8.8 | 38.62 | 2.45 | 4.67 | 6.2 | 4.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.031 | 2.3 | 1.80518 / 25.42 | element 1 |
| 2 | 32.519 | 7.41 | 1.48749 / 70.23 | element 2 |
| 3 | -73030 | d3 | air |  |
| 4 | 43.698 | 2.2 | 1.72916 / 54.68 | element 3 |
| 5 | 10.143 | 5.84 | air |  |
| 6 | -94.83 | 1.28 | 1.48749 / 70.23 | element 4 |
| 7 | 11.5 | 2.29 | 1.84666 / 23.78 | element 5 |
| 8 | 17.005 | d8 | air |  |
| 9 | infinity | 0.8 | air | stop |
| 10 | 12.368 | 5.12 | 1.6935 / 53.2 | element 6, asphere |
| 11 | -34.92 | 0.26 | air |  |
| 12 | 12.095 | 1 | 1.76182 / 26.52 | element 7 |
| 13 | 6.605 | 3.91 | 1.497 / 81.54 | element 8 |
| 14 | -33.193 | d14 | air |  |
| 15 | -31.694 | 1.21 | 1.7725 / 49.6 | element 9 |
| 16 | 7.725 | d16 | air |  |
| 17 | 11.937 | 5.24 | 1.58313 / 59.46 | element 10, asphere |
| 18 | -12.844 | 1.09 | 1.84666 / 23.78 | element 11 |
| 19 | -20.241 | d19 | air |  |
| 20 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -9.58801E-05 | -4.4997E-07 | 3.9871E-09 |
| 17 | 0 | -1.07599E-04 | 6.44468E-07 | -8.77307E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.28 | mm | 0.0291 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 16.1 | mm | 0.0644 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

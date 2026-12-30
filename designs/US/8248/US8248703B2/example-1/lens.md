# Zoom lens, 7 elements, 5 to 18.18 mm, f/2.08 to 5.52

- lens: US8248703B2/example-1
- source: US8248703B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 18.18
- f_number: 2.08 to 5.52
- half_field_deg: 34.22 to 12.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 5 to 18.18 mm at f/2.08
to 5.52, with a half field of 34.22 to 12.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.08 | 34.22 | 15.18 | 3.17 | 3.76 |
| 2 | 11.44 | 4.68 | 18.72 | 4.95 | 11.65 | 3.4 |
| 3 | 18.18 | 5.52 | 12.03 | 2 | 20.14 | 3.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10581.732 | 1.05 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 5.636 | 2.44 | air | asphere |
| 3 | 10.419 | 1.7 | 1.92286 / 18.9 | element 2 |
| 4 | 21.722 | d4 | air |  |
| 5 | infinity | -0.1 | air | stop |
| 6 | 6.186 | 1.99 | 1.6935 / 53.2 | element 3, asphere |
| 7 | 119.843 | 0.5 | air | asphere |
| 8 | 8.293 | 1.74 | 1.6968 / 55.5 | element 4 |
| 9 | 213.475 | 0.53 | 1.80518 / 25.4 | element 5 |
| 10 | 4.117 | 1.42 | air |  |
| 11 | 11 | 0.96 | 1.8061 / 40.9 | element 6 |
| 12 | 60.52 | 0.76 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 22.53 | 1.75 | 1.60311 / 60.6 | element 7 |
| 15 | -27.828 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -1.38805E-04 | 7.17177E-06 | -1.2173E-07 | 6.89682E-10 |
| 2 | -1.98273 | 7.51437E-04 | -3.27004E-06 | 3.37011E-07 | -7.59294E-09 |
| 6 | -0.110011 | -1.84607E-04 | 4.36626E-06 | 1.83467E-07 | 6.15066E-08 |
| 7 | -3162 | 4.01015E-04 | -9.2954E-06 | 2.35305E-06 | -1.99365E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.44 | mm | 0.0458 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 18.18 | mm | 0.0727 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

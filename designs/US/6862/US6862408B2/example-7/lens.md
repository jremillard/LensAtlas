# Zoom lens, 9 elements, 3.774 to 10.881 mm, f/2.97 to 4.5

- lens: US6862408B2/example-7
- source: US6862408B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.774 to 10.881
- f_number: 2.97 to 4.5
- half_field_deg: 42.9 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 2
aspheric surfaces. The focal length is 3.774 to 10.881 mm at f/2.97 to 4.5, with a half field of
42.9 to 17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.774 | 2.97 | 42.9 | 21.54 | 1.2 | 1.2 |
| 2 | 6.546 | 3.62 | 27.6 | 9.26 | 5.77 | 1.1 |
| 3 | 10.881 | 4.5 | 17.3 | 1.9 | 11.87 | 1.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.082 | 1.4 | 1.58913 / 61.14 | element 1 |
| 2 | 12.719 | 3.66 | air |  |
| 3 | 24.428 | 1.5 | 1.6935 / 53.21 | element 2 |
| 4 | 5.93 | 3.42 | air | asphere |
| 5 | 11.043 | 2.93 | 1.84666 / 23.78 | element 3 |
| 6 | 18.335 | d6 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | 31.458 | 1.31 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -40.051 | 0.1 | air |  |
| 10 | 6.689 | 3 | 1.79952 / 42.22 | element 5 |
| 11 | 1112.11 | 0.75 | 1.84666 / 23.78 | element 6 |
| 12 | 5.112 | 1.98 | air |  |
| 13 | -105.042 | 1.71 | 1.6968 / 55.53 | element 7 |
| 14 | -13.133 | d14 | air |  |
| 15 | 12.617 | 3.04 | 1.51633 / 64.14 | element 8 |
| 16 | -15.1 | 0.8 | 1.78472 / 25.68 | element 9 |
| 17 | -24.333 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.662 | 3.24127E-06 | -1.03867E-09 | 1.21579E-09 | -2.40782E-10 |
| 8 | -0.798 | -9.6286E-05 | 1.4238E-06 | -2.2015E-07 | 2.0882E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.774 | mm | 0.0151 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 6.546 | mm | 0.0262 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 10.881 | mm | 0.0435 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

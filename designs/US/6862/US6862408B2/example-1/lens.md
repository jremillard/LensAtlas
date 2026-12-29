# Zoom lens, 9 elements, 3.76 to 10.834 mm, f/2.55 to 4

- lens: US6862408B2/example-1
- source: US6862408B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.76 to 10.834
- f_number: 2.55 to 4
- half_field_deg: 43.1 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 3
aspheric surfaces. The focal length is 3.76 to 10.834 mm at f/2.55 to 4, with a half field of 43.1
to 16.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.76 | 2.55 | 43.1 | 18.8 | 0.8 | 2.64 |
| 2 | 6.512 | 3.11 | 26.9 | 7.81 | 6.85 | 1.2 |
| 3 | 10.834 | 4 | 16.5 | 1.8 | 14.09 | 0.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.863 | 0.8 | 1.58913 / 61.14 | element 1 |
| 2 | 8.727 | 3.23 | air |  |
| 3 | 13.958 | 0.8 | 1.58913 / 61.14 | element 2 |
| 4 | 5.417 | 3.5 | air | asphere |
| 5 | 10.862 | 2.9 | 1.84666 / 23.78 | element 3 |
| 6 | 16.667 | d6 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | 32.314 | 1.29 | 1.801 / 34.97 | element 4, asphere |
| 9 | -39.109 | 0.1 | air |  |
| 10 | 6.376 | 2.11 | 1.7859 / 44.2 | element 5 |
| 11 | 263.101 | 0.75 | 1.84666 / 23.78 | element 6 |
| 12 | 5.345 | 1.61 | air |  |
| 13 | -205.936 | 1.55 | 1.48749 / 70.23 | element 7 |
| 14 | -10.013 | d14 | air |  |
| 15 | 26.276 | 1.68 | 1.497 / 81.54 | element 8 |
| 16 | 37.524 | d16 | air |  |
| 17 | -77283.543 | 2.36 | 1.497 / 81.54 | element 9, asphere |
| 18 | -10.224 | 1 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.688 | -1.33236E-04 | -2.28141E-06 | -1.99065E-16 | -6.74877E-10 |
| 8 | -0.001 | -1.19858E-04 | -1.5506E-07 | -1.4768E-07 | 1.71581E-09 |
| 17 | 0.001 | -6.5916E-04 | -4.38111E-09 | -2.00709E-09 | 2.22153E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.76 | mm | 0.015 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.512 | mm | 0.026 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10.834 | mm | 0.0433 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 10.7289). The
  patent means something else, or the number was misread.

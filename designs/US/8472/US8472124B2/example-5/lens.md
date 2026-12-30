# Zoom lens, 10 elements, 4.8 to 33.596 mm, f/3.17 to 5.98

- lens: US8472124B2/example-5
- source: US8472124B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 33.596
- f_number: 3.17 to 5.98
- half_field_deg: 42.8 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length
is 4.8 to 33.596 mm at f/3.17 to 5.98, with a half field of 42.8 to 6.4 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79983 | 3.174 | 42.8 | 0.4 | 8.35272 | 2.59985 | 3.41096 |
| 2 | 12.583 | 4.5381 | 16.5 | 5.98091 | 3.66384 | 7.50935 | 3.35519 |
| 3 | 33.596 | 5.98 | 6.4 | 11.98433 | 0.7 | 13.73158 | 1.4963 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4663 | 0.1 | 1.67233 / 20.43 | element 1, asphere |
| 2 | 8.9239 | 3.2438 | 1.53071 / 55.69 | element 2, asphere |
| 3 | 80.2135 | d3 | air | asphere |
| 4 | 79.3433 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 4.1306 | 2.1 | air |  |
| 6 | -25.9148 | 0.7 | 1.67233 / 20.43 | element 4, asphere |
| 7 | -5.8875 | 0.8 | 1.53071 / 55.69 | element 5, asphere |
| 8 | -126.3265 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 5.7632 | 1.8182 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -6.6203 | 0.1 | air | asphere |
| 12 | 7.6392 | 1.5965 | 1.6968 / 55.53 | element 7 |
| 13 | -9.8103 | 0.3 | 1.69895 / 30.13 | element 8 |
| 14 | 3.3939 | d14 | air |  |
| 15 | -13.6893 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -7.9621 | d16 | air |  |
| 17 | 17.788 | 1.2 | 1.53071 / 55.69 | element 10, asphere |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.1391E-05 | 5.1473E-07 | 4.092E-09 | 0 |
| 2 | 0 | -9.2193E-05 | 9.4839E-07 | -9.06E-09 | 0 |
| 3 | 0 | -4.6044E-05 | 1.955E-06 | -1.0651E-08 | 2.1481E-11 |
| 6 | 33.6337 | -1.3121E-03 | -8.3098E-06 | -9.1876E-06 | 3.5975E-07 |
| 7 | 0 | -4.0609E-04 | -1.418E-04 | 0 | 0 |
| 8 | 0 | -2.4719E-03 | 6.6484E-06 | -3.3473E-06 | 0 |
| 10 | 0.0506 | -3.1629E-03 | -6.901E-05 | -3.1667E-05 | -3.8409E-06 |
| 11 | -6.1104 | -3.3678E-03 | 7.4962E-05 | -5.0123E-05 | 0 |
| 17 | 0 | -1.2383E-03 | 2.6812E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79983 | mm | 0.0192 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.8 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.583 | mm | 0.0503 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 33.596 | mm | 0.134 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

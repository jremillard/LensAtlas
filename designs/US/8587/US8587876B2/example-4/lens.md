# Zoom lens, 7 elements, 5.09 to 24.97 mm, f/3.49 to 7.17

- lens: US8587876B2/example-4
- source: US8587876B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 24.97
- f_number: 3.49 to 7.17
- half_field_deg: 39.66 to 8.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 5.09 to 24.97 mm at f/3.49 to 7.17, with a half field of 39.66 to 8.86 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.49 | 39.665 | 11.29 | 0.9 | 4.03 |
| 2 | 10.7 | 6.42 | 19.86 | 6.29 | 15.44 | 1.83 |
| 3 | 24.97 | 7.17 | 8.86 | 0.32 | 33.67 | 0.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.238 | 0.97 | 1.57099 / 50.8 | element 1, asphere |
| 2 | 10.198 | 1.79 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 27.577 | 1.65 | 1.80486 / 24.74 | element 2, asphere |
| 6 | -248.615 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.102 | 2.35 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -19.452 | 0.11 | air | asphere |
| 10 | 11.396 | 3.49 | 1.76182 / 26.52 | element 4 |
| 11 | 26.986 | 0.4 | 1.84666 / 23.78 | element 5 |
| 12 | 4.483 | d12 | air |  |
| 13 | 12.551 | 2.84 | 1.4971 / 81.56 | element 6 |
| 14 | -9.264 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.149 | 1.24123E-03 | -1.88658E-05 | 1.76166E-07 |
| 2 | -0.149 | 3.28576E-04 | 1.19173E-05 | -4.0466E-07 |
| 5 | 0 | -1.45448E-04 | 8.41788E-06 | 1.74649E-07 |
| 6 | 0 | -7.60953E-05 | 2.3668E-06 | 4.22615E-07 |
| 8 | 0 | -4.9446E-04 | -6.93478E-06 | 0 |
| 9 | 0 | 2.28491E-04 | -1.77725E-06 | 0 |
| 14 | 0 | 6.95504E-04 | -1.77725E-06 | 0 |
| 15 | 0 | -7.44516E-04 | 1.84347E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 24.97 | mm | 0.0999 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 24.7765). The
  patent means something else, or the number was misread.

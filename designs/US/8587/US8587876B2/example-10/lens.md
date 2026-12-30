# Zoom lens, 7 elements, 5.1 to 24.44 mm, f/3.5 to 7.03

- lens: US8587876B2/example-10
- source: US8587876B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 24.44
- f_number: 3.5 to 7.03
- half_field_deg: 39.52 to 9.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 5.1 to 24.44 mm at f/3.5 to 7.03, with a half field of 39.52 to 9.04 degrees. The table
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
| 1 | 5.1 | 3.5 | 39.52 | 11.3 | 0.98 | 3.88 |
| 2 | 10.82 | 6.5 | 19.625 | 6.32 | 15.64 | 1.55 |
| 3 | 24.44 | 7.03 | 9.035 | 0.35 | 33.32 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.089 | 0.97 | 1.57099 / 50.8 | element 1, asphere |
| 2 | 10.418 | 1.79 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 27.738 | 1.65 | 1.80486 / 24.74 | element 2, asphere |
| 6 | -245.969 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.094 | 2.35 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -19.599 | 0.11 | air | asphere |
| 10 | 11.31 | 3.49 | 1.76182 / 26.52 | element 4 |
| 11 | 27.648 | 0.4 | 1.84666 / 23.78 | element 5 |
| 12 | 4.463 | d12 | air |  |
| 13 | 12.547 | 2.84 | 1.4971 / 81.56 | element 6 |
| 14 | -9.246 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.054 | 1.24966E-03 | -1.80834E-05 | 1.65562E-07 |
| 2 | 0.054 | 2.76695E-04 | 1.23601E-05 | -3.91111E-07 |
| 5 | 0 | -1.77183E-04 | 5.78325E-06 | 2.4614E-07 |
| 6 | 0 | -9.94457E-05 | -7.16642E-09 | 4.66973E-07 |
| 8 | 0 | -4.95489E-04 | -7.16103E-06 | 0 |
| 9 | 0 | 2.26216E-04 | -1.51451E-06 | 0 |
| 14 | 0 | 6.84926E-04 | -1.51451E-06 | 0 |
| 15 | 0 | -7.41285E-04 | 1.80025E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 10.82 | mm | 0.0433 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 24.44 | mm | 0.0978 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 24.2389). The
  patent means something else, or the number was misread.

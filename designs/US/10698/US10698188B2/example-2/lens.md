# Zoom lens, 13 elements, 28.1 to 81.2 mm, f/3.6 to 6

- lens: US10698188B2/example-2
- source: US10698188B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.1 to 81.2
- f_number: 3.6 to 6
- half_field_deg: 39.3 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, imaging
apparatus, and method for manufacturing variable magnification optical system". It has 13 elements
and 3 aspheric surfaces. The focal length is 28.1 to 81.2 mm at f/3.6 to 6, with a half field of
39.3 to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.1 | 3.6 | 39.3 | 3 | 15.82 | 10.03 | 16.37 |
| 2 | 39.1 | 4.6 | 29.3 | 5.28 | 9.46 | 5.3 | 29.76 |
| 3 | 81.2 | 6 | 14.5 | 34.73 | 1.2 | 3.92 | 42.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.8244 | 2 | 1.80518 / 25.45 | element 1 |
| 2 | 35.6484 | 9.11 | 1.63854 / 55.34 | element 2 |
| 3 | 181.0912 | d3 | air |  |
| 4 | 95.5564 | 1.5 | 1.804 / 46.6 | element 3, asphere |
| 5 | 14.4419 | 8.8 | air |  |
| 6 | -104.0414 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 31.0596 | 0.1 | air |  |
| 8 | 22.6472 | 4 | 1.7552 / 27.57 | element 5 |
| 9 | 210.8334 | d9 | air |  |
| 10 | 23.4456 | 3 | 1.618 / 63.34 | element 6 |
| 11 | -658.7055 | 4.96 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 145.1295 | 4 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -13.9631 | 1 | 1.7552 / 27.57 | element 8 |
| 15 | -29.2259 | 2 | air |  |
| 16 | -65 | 2.8 | 1.7552 / 27.57 | element 9 |
| 17 | -13.1839 | 1 | 1.6727 / 32.19 | element 10 |
| 18 | 39.0356 | 2 | air |  |
| 19 | -298.7544 | 2 | 1.51823 / 58.82 | element 11 |
| 20 | -27.2336 | d20 | air |  |
| 21 | -250 | 4 | 1.58913 / 61.22 | element 12 |
| 22 | -31.3591 | 3.7 | air | asphere |
| 23 | -21.5784 | 2.2 | 1.58913 / 61.22 | element 13 |
| 24 | -1521.852 | d24 | air |  |
| 25 | infinity | 2 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.19631E-07 | -7.19631E-09 | -3.84239E-11 | -5.62787E-14 |
| 13 | 0 | -3.82892E-05 | 2.39543E-08 | -4.31977E-09 | 5.50769E-11 |
| 22 | 0 | 1.98292E-06 | -5.9906E-08 | 5.18983E-10 | -1.30187E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.1 | mm | 0.112 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.3 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 81.2 | mm | 0.325 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.0775). The
  patent means something else, or the number was misread.
- **Doubtful values:** the patent prints A4 and A6 of surface 4 with the same digits (-7.19631E-07
  and -7.19631E-09), so one of them is probably a copy. With the printed numbers the image of a
  point is 10 um wide per mm of focal length. The printed numbers are kept.

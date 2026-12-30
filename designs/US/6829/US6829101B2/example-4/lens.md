# Zoom lens, 11 elements, 6.39642 to 62.69469 mm, f/2.791 to 3.6078

- lens: US6829101B2/example-4
- source: US6829101B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39642 to 62.69469
- f_number: 2.791 to 3.6078
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39642 to 62.69469 mm at f/2.791 to
3.6078, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39642 | 2.791 | 30.3 | 1 | 23.39496 | 5.18696 | 3.94257 | 4.87221 |
| 2 | 19.90012 | 3.4716 | 10.3 | 13.02304 | 11.37193 | 0.97626 | 5.33431 | 7.69115 |
| 3 | 62.69469 | 3.6078 | 3.3 | 22.19501 | 2.2 | 0.8 | 10.93395 | 2.26774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2398 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.7754 | 0.16 | air |  |
| 3 | 31.6906 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -390.6903 | 0.15 | air |  |
| 5 | 25.5787 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 88.2493 | d6 | air |  |
| 7 | 98.0703 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.1048 | 4.2 | air |  |
| 9 | -24.3003 | 0.85 | 1.51742 / 52.43 | element 5 |
| 10 | 9.9255 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 56.1004 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.7319 | 3.5 | 1.58913 / 61.15 | element 7, asphere |
| 14 | -9.9174 | 0.8 | 1.7725 / 49.6 | element 8 |
| 15 | -21.1212 | 0.2 | air |  |
| 16 | 9.5539 | 2.2 | 1.497 / 81.54 | element 9 |
| 17 | -26.0741 | 0.8 | 1.72047 / 34.71 | element 10 |
| 18 | 5.0712 | d18 | air |  |
| 19 | 12.858 | 2.9 | 1.58913 / 61.15 | element 11, asphere |
| 20 | -35.2494 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9665 | 6.2484E-05 | 3.114E-07 | 7.2537E-09 | 0 |
| 19 | 0.4582 | -1.4134E-04 | -2.6646E-05 | 1.7736E-06 | -5.1345E-08 |
| 20 | 29.8614 | -1.0841E-04 | -2.6708E-05 | 1.7081E-06 | -4.3709E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39642 | mm | 0.0256 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 19.90012 | mm | 0.0796 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 62.69469 | mm | 0.251 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

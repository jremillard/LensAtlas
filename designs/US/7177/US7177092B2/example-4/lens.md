# Zoom lens, 14 elements, 7.27 to 34.9 mm, f/2.4 to 2.8

- lens: US7177092B2/example-4
- source: US7177092B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.27 to 34.9
- f_number: 2.4 to 2.8
- half_field_deg: 39.15 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Wide-angle, high-zoom-ratio zoom lens". It has
14 elements and 3 aspheric surfaces. The focal length is 7.27 to 34.9 mm at f/2.4 to 2.8, with a
half field of 39.15 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.27 | 2.4 | 39.15 | 0.48 | 19.98765 | 1.0146 | 1 | 4.56508 | 1 |
| 2 | 15.8 | 2.6 | 19.48 | 12.54231 | 7.08603 | 0.8 | 5.72378 | 3.94182 | 3.33102 |
| 3 | 34.9 | 2.8 | 9.1 | 28.34515 | 1.6 | 0.8 | 10.17114 | 6.7004 | 3.40282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.1005 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | 34.3761 | 5.9726 | 1.48749 / 70.23 | element 2 |
| 3 | 117.4565 | 0.2 | air |  |
| 4 | 63.005 | 3.3423 | 1.75985 / 51.36 | element 3 |
| 5 | 325.9279 | d5 | air |  |
| 6 | 59.8701 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 10.2502 | 3.2639 | air |  |
| 8 | 19.2348 | 1.5 | 1.48749 / 70.23 | element 5 |
| 9 | 10.5767 | 5.1252 | air | asphere |
| 10 | -16.6188 | 1 | 1.497 / 81.54 | element 6 |
| 11 | 16.422 | 3.487 | 1.84418 / 26.48 | element 7 |
| 12 | -4946.4187 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 14.5337 | 4.5 | 1.69248 / 53.27 | element 8, asphere |
| 15 | -48.0115 | 1.5677 | air | asphere |
| 16 | 226.1916 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 11.5905 | 7.116 | 1.497 / 81.54 | element 10 |
| 18 | -14.9646 | d18 | air |  |
| 19 | 21.3539 | 4.2958 | 1.84666 / 23.78 | element 11 |
| 20 | -12.7046 | 1 | 1.801 / 34.97 | element 12 |
| 21 | 9.5418 | d21 | air |  |
| 22 | 10.7698 | 5.5 | 1.497 / 81.54 | element 13 |
| 23 | -21.2597 | 1 | 1.84666 / 23.78 | element 14 |
| 24 | -103.7772 | d24 | air |  |
| 25 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 27 | infinity | 0.8 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -6.9623E-05 | 6.0033E-07 | -2.4934E-08 | 2.3313E-10 |
| 14 | 0 | -1.7198E-05 | 7.9988E-07 | -5.9751E-09 | 1.665E-10 |
| 15 | 0 | 1.0973E-04 | 8.3923E-07 | -6.8836E-09 | 2.6572E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27 | mm | 0.0291 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

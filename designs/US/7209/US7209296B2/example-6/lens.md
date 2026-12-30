# Zoom lens, 4 elements, 6.081 to 18.215 mm, f/3.2 to 5.37

- lens: US7209296B2/example-6
- source: US7209296B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.081 to 18.215
- f_number: 3.2 to 5.37
- half_field_deg: 31.7 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length is 6.081 to
18.215 mm at f/3.2 to 5.37, with a half field of 31.7 to 11.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.0806 | 3.1976 | 31.7 | 14.5976 | 8.0615 |
| 2 | 11.7818 | 4.2126 | 17.2 | 4.7205 | 12.0938 |
| 3 | 18.2149 | 5.367 | 11.1 | 1 | 16.7288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.3593 | 1 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.8561 | 1.5218 | air | asphere |
| 3 | 7.443 | 1.7503 | 1.90366 / 31.31 | element 2 |
| 4 | 13.6272 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 4.6713 | 3.5824 | 1.497 / 81.54 | element 3, asphere |
| 7 | -6.6499 | 0.2264 | air | asphere |
| 8 | -18.5581 | 1 | 1.68893 / 31.08 | element 4, asphere |
| 9 | 15.0264 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -5.9981E-05 | 0 | 0 |
| 2 | -0.6453 | 2.3718E-04 | 0 | 0 |
| 6 | 0 | -1.112E-03 | 1.0075E-05 | -1.665E-05 |
| 7 | 0 | 3.2283E-03 | -7.9085E-04 | 3.2257E-05 |
| 8 | 0 | 4.5672E-03 | -7.908E-04 | 2.1571E-05 |
| 9 | 13.2252 | 3.9321E-03 | -1.0714E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0806 | mm | 0.0243 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 11.7818 | mm | 0.0471 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 18.2149 | mm | 0.0729 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

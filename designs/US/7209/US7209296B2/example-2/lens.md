# Zoom lens, 4 elements, 6.004 to 17.94 mm, f/3.04 to 5.23

- lens: US7209296B2/example-2
- source: US7209296B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.004 to 17.94
- f_number: 3.04 to 5.23
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length is 6.004 to
17.94 mm at f/3.04 to 5.23, with a half field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.0042 | 3.0434 | 3 | 13.2974 | 9.4288 |
| 2 | 11.9902 | 4.1365 | not given | 4.5198 | 14.4655 |
| 3 | 17.9396 | 5.2256 | not given | 1.6 | 19.5101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48 | 1 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 5.6908 | 1.4977 | air | asphere |
| 3 | 7.4496 | 1.5669 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 12.8049 | d4 | air | asphere |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.7641 | 2.3639 | 1.497 / 81.54 | element 3, asphere |
| 7 | -7.9339 | 0.8763 | air | asphere |
| 8 | -4.2374 | 1.0952 | 1.84666 / 23.78 | element 4, asphere |
| 9 | -6.5441 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.459E-04 | 0 |
| 2 | 0 | -6.5163E-04 | 4.4567E-05 |
| 3 | 0 | -8.9735E-04 | 4.6463E-05 |
| 4 | 0 | -6.1437E-04 | 3.0689E-05 |
| 6 | 0 | -2.0881E-04 | 0 |
| 7 | 0 | 3.7741E-03 | 0 |
| 8 | 0 | 1.1838E-02 | -1.4228E-04 |
| 9 | 0 | 7.3941E-03 | 1.0081E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0042 | mm | 0.024 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.9902 | mm | 0.048 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.9396 | mm | 0.0718 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

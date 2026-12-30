# Zoom lens, 4 elements, 6.006 to 17.92 mm, f/3.14 to 5.51

- lens: US7209296B2/example-1
- source: US7209296B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.006 to 17.92
- f_number: 3.14 to 5.51
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length is 6.006 to
17.92 mm at f/3.14 to 5.51, with a half field of 3 degrees. The table gives 3 positions.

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
| 1 | 6.0061 | 3.1351 | 3 | 14.5657 | 9.3815 |
| 2 | 11.9936 | 4.3092 | not given | 4.8297 | 13.9712 |
| 3 | 17.9196 | 5.5123 | not given | 1.6 | 18.554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.3012 | 1 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 6.1213 | 1.5886 | air | asphere |
| 3 | 7.8091 | 1.6298 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 12.6372 | d4 | air | asphere |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.5177 | 2.1059 | 1.58913 / 61.14 | element 3, asphere |
| 7 | -11.6839 | 0.5364 | air | asphere |
| 8 | -4.0191 | 1.0393 | 1.84666 / 23.78 | element 4, asphere |
| 9 | -6.9703 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 9.0166E-05 | 0 |
| 2 | 0 | -4.11E-04 | 2.637E-05 |
| 3 | 0 | -7.3294E-04 | 2.6541E-05 |
| 4 | 0 | -5.6865E-04 | 1.6975E-05 |
| 6 | 0 | 5.0962E-04 | 0 |
| 7 | 0 | 3.6845E-03 | 0 |
| 8 | 0 | 1.3837E-02 | -2.1725E-04 |
| 9 | 0 | 9.2372E-03 | 1.5395E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0061 | mm | 0.024 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.9936 | mm | 0.048 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 17.9196 | mm | 0.0717 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

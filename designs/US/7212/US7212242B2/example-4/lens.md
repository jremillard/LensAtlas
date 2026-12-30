# Zoom lens, 4 elements, 5.52504 to 15.98209 mm, f/2.9283 to 4.5

- lens: US7212242B2/example-4
- source: US7212242B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.52504 to 15.98209
- f_number: 2.9283 to 4.5
- half_field_deg: 31 to 11.735
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.52504 to 15.98209 mm at f/2.9283 to 4.5,
with a half field of 31 to 11.735 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|---|
| 1 | 5.52504 | 2.9283 | 31 | 3.15754 | 19.07192 | 6.86971 |
| 2 | 7.90361 | 3.2981 | 22.785 | 2.83342 | 10.96142 | 8.50151 |
| 3 | 15.98209 | 4.5 | 11.735 | 3.17975 | 0.39391 | 13.807 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.3163 | 1.2 | 1.788 / 47.37 | element 1, asphere |
| 2 | 6.3077 | d2 | air | asphere |
| 3 | 15.6288 | 1.6305 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 29.8364 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 6.1475 | 4.3722 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -7.5487 | 0 | air | asphere |
| 8 | 1278000 | 0.8 | 1.78472 / 25.68 | element 4, asphere |
| 9 | 6.1534 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.1781E-04 | -2.47E-06 | 6.7661E-09 |
| 2 | 0 | 2.9274E-06 | 5.4318E-07 | -2.7932E-07 |
| 3 | 0 | -6.876E-04 | -5.4772E-06 | -2.7113E-07 |
| 4 | 0 | -7.6115E-04 | -5.5172E-06 | -1.2101E-07 |
| 6 | 0 | -7.9971E-04 | -3.27E-05 | -5.6059E-06 |
| 7 | 0 | -6.4906E-04 | -1.1601E-05 | -1.324E-07 |
| 8 | 0 | -1.3589E-05 | 5.4041E-08 | 2.3274E-06 |
| 9 | 0 | 2.3384E-03 | 1.3074E-04 | 3.0058E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.52504 | mm | 0.0221 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.90361 | mm | 0.0316 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 15.98209 | mm | 0.0639 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

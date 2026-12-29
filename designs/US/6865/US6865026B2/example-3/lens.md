# Zoom lens, 5 elements, 6.071 to 12.065 mm, f/2.89 to 4.54

- lens: US6865026B2/example-3
- source: US6865026B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.071 to 12.065
- f_number: 2.89 to 4.54
- half_field_deg: 32.2 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.071 to 12.065 mm at
f/2.89 to 4.54, with a half field of 32.2 to 17.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.071 | 2.89 | 32.2 | 8.42 | 3.47 | 2.86 |
| 2 | 8.435 | 3.61 | 23.9 | 5.1 | 8.29 | 1.33 |
| 3 | 12.065 | 4.54 | 17.2 | 1.46 | 12.92 | 0.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.403 | 1 | 1.497 / 81.54 | element 1 |
| 2 | 6.426 | 2.59 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 45.064 | 1.2 | 1.58423 / 30.49 | element 2, asphere |
| 6 | 41.299 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 4.982 | 2.86 | 1.7433 / 49.33 | element 3, asphere |
| 9 | -19.763 | 0.3 | air | asphere |
| 10 | 10.671 | 0.8 | 1.78472 / 25.68 | element 4 |
| 11 | 3.312 | d11 | air |  |
| 12 | infinity | 2 | 1.51633 / 64.14 | element 5 |
| 13 | -9.083 | d13 | air |  |
| 14 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.84126E-04 | -1.87411E-05 | 3.49505E-06 | 0 |
| 6 | 0 | 7.42301E-04 | -3.81867E-05 | 6.23611E-06 | 0 |
| 8 | 0 | -1.03059E-03 | -3.70672E-05 | 1.3303E-07 | -3.18164E-07 |
| 9 | 0 | 1.2268E-04 | 3.61206E-05 | -1.91324E-05 | 1.13751E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.071 | mm | 0.0243 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.435 | mm | 0.0337 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.065 | mm | 0.0483 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 7 elements, 5.25 to 24.91 mm, f/1.86 to 5.88

- lens: US9588322B2/example-1
- source: US9588322B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 24.91
- f_number: 1.86 to 5.88
- half_field_deg: 44.95 to 11.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and manufacturing
method for the zoom lens". It has 7 elements and 5 aspheric surfaces. The focal length is 5.25 to
24.91 mm at f/1.86 to 5.88, with a half field of 44.95 to 11.06 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.25 | 1.86 | 44.955 | 19.6486 | 4.8443 | 2.8508 |
| 2 | 11.65 | 3.5 | 23.235 | 7.2725 | 13.5334 | 2.2801 |
| 3 | 24.91 | 5.88 | 11.06 | 1.63 | 30.1052 | 2.0561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -325.23 | 0.7 | 1.81 / 40.99 | element 1 |
| 2 | 6.4609 | 3.6126 | air | asphere |
| 3 | 14.8609 | 1.55 | 2.1478 / 17.34 | element 2, asphere |
| 4 | 25.2256 | d4 | air | asphere |
| 5 | infinity | 0.35 | air | stop |
| 6 | 7.9487 | 2.55 | 1.72903 / 54.04 | element 3, asphere |
| 7 | -103.5336 | 0.1 | air | asphere |
| 8 | 9.3639 | 2.6 | 1.7725 / 49.62 | element 4 |
| 9 | -25.2879 | 0.6 | 2.001 / 29.14 | element 5 |
| 10 | 5.2126 | 1.0513 | air |  |
| 11 | 20.5 | 1.9 | 1.57957 / 53.74 | element 6 |
| 12 | -23.149 | 0.3 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 24.8104 | 2 | 1.603 / 65.44 | element 7 |
| 15 | -35.771 | d15 | air |  |
| 16 | infinity | 0.4 | 1.5168 / 64.12 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7382 | 1.17435E-05 | 1.31694E-06 | -4.48411E-08 | 3.76222E-10 |
| 3 | 0 | -5.84911E-05 | -3.75428E-08 | 4.84872E-10 | 0 |
| 4 | 0 | -8.03957E-05 | 0 | 0 | 0 |
| 6 | -0.5703 | 0 | 2.50421E-09 | 0 | 0 |
| 7 | 0 | 5.581669E-05 | -5.00534E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.955 deg, position 1 | 4.3 | mm | 0.086 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.65 | mm | 0.0466 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24.91 | mm | 0.0996 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

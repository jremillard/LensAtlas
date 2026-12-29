# Zoom lens, 8 elements, 3.76 to 10.853 mm, f/2.89 to 4.5

- lens: US6862408B2/example-6
- source: US6862408B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.76 to 10.853
- f_number: 2.89 to 4.5
- half_field_deg: 42.3 to 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 8 elements and 3
aspheric surfaces. The focal length is 3.76 to 10.853 mm at f/2.89 to 4.5, with a half field of 42.3
to 17.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 3.76 | 2.89 | 42.3 | 21.11 | 1 | 0.78 |
| 2 | 6.397 | 3.41 | 27.9 | 8.25 | 4.21 | 1.23 |
| 3 | 10.853 | 4.5 | 17.1 | 1.8 | 11.45 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.911 | 0.8 | 1.62299 / 58.16 | element 1 |
| 2 | 11.068 | 2.78 | air |  |
| 3 | 15.252 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 5.879 | 3.27 | air | asphere |
| 5 | 10.978 | 2.82 | 1.84666 / 23.78 | element 3 |
| 6 | 19.975 | d6 | air |  |
| 7 | infinity | 1.6 | air | stop |
| 8 | 29.758 | 1.31 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -32.015 | 0.1 | air |  |
| 10 | 6.838 | 3.45 | 1.7859 / 44.2 | element 5 |
| 11 | 1130.844 | 0.75 | 1.84666 / 23.78 | element 6 |
| 12 | 4.987 | 1.72 | air |  |
| 13 | -345.379 | 1.59 | 1.48749 / 70.23 | element 7 |
| 14 | -11.493 | d14 | air |  |
| 15 | 12.194 | 3.27 | 1.497 / 81.54 | element 8, asphere |
| 16 | -18.566 | d16 | air |  |
| 17 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 21 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.617 | -1.93253E-05 | -2.75457E-07 | -6.46843E-10 | -3.955E-10 |
| 8 | -0.087 | -8.72704E-05 | 8.8263E-07 | -2.16086E-07 | 2.0392E-09 |
| 15 | 0.548 | -1.59439E-04 | -1.63544E-07 | -9.44027E-09 | -9.77603E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.76 | mm | 0.015 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 6.397 | mm | 0.0256 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 10.853 | mm | 0.0434 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

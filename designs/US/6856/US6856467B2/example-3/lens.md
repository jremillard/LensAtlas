# Zoom lens, 7 elements, 7.92 to 22.795 mm, f/2.6 to 4.5

- lens: US6856467B2/example-3
- source: US6856467B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.92 to 22.795
- f_number: 2.6 to 4.5
- half_field_deg: 29.17 to 10.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.92 to 22.795 mm at f/2.6 to 4.5, with a half field of 29.17
to 10.97 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 7.92 | 2.6 | 29.17 | 18.98 | 7.72 | 3.51 |
| 2 | 12.18 | 3.14 | 19.95 | 9.75 | 13.27 | 2.98 |
| 3 | 22.795 | 4.5 | 10.97 | 1.7 | 26.19 | 1.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.15 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 6.699 | 3.4 | air | asphere |
| 3 | 12.899 | 2 | 1.84666 / 23.78 | element 2 |
| 4 | 26.361 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 28.208 | 1.6 | 1.60311 / 60.64 | element 3, asphere |
| 7 | -48.622 | 0.1 | air |  |
| 8 | 7.673 | 2.8 | 1.6968 / 55.53 | element 4, asphere |
| 9 | 36.338 | 1.24 | 1.74077 / 27.79 | element 5 |
| 10 | 6.204 | 1.25 | air |  |
| 11 | -272.994 | 1.95 | 1.497 / 81.54 | element 6 |
| 12 | -12.449 | d12 | air |  |
| 13 | 17.529 | 2.3 | 1.48749 / 70.23 | element 7 |
| 14 | 181.45 | d14 | air |  |
| 15 | infinity | 1.3 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.23 | -1.71927E-04 | -2.7278E-06 | -1.7135E-09 | -1.10011E-09 |
| 6 | -15.372 | -2.98788E-05 | 0 | 0 | 0 |
| 8 | -0.202 | 7.5895E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.92 | mm | 0.0317 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.18 | mm | 0.0487 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.795 | mm | 0.0912 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 7 elements, 7.955 to 22.808 mm, f/2.77 to 4.9

- lens: US6856467B2/example-2
- source: US6856467B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.955 to 22.808
- f_number: 2.77 to 4.9
- half_field_deg: 29.17 to 11.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.955 to 22.808 mm at f/2.77 to 4.9, with a half field of
29.17 to 11.02 degrees. The table gives 3 positions.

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
| 1 | 7.955 | 2.77 | 29.17 | 19.33 | 7.59 | 3.95 |
| 2 | 13.591 | 3.63 | 18.09 | 9.25 | 15.76 | 2.88 |
| 3 | 22.808 | 4.9 | 11.02 | 2.6 | 26.52 | 3.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.168 | 1.15 | 1.7433 / 49.33 | element 1 |
| 2 | 6.93 | 3.52 | air | asphere |
| 3 | 13.253 | 1.72 | 1.84666 / 23.78 | element 2 |
| 4 | 26.361 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 31.81 | 1.7 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -29.05 | 0.1 | air | asphere |
| 8 | 6.999 | 2.08 | 1.6935 / 53.2 | element 4 |
| 9 | 14.639 | 1.92 | 1.84666 / 23.78 | element 5 |
| 10 | 5.564 | 1.29 | air |  |
| 11 | 103.001 | 1.49 | 1.48749 / 70.23 | element 6 |
| 12 | -16.422 | d12 | air |  |
| 13 | 19.178 | 2.31 | 1.48749 / 70.23 | element 7 |
| 14 | -65.336 | d14 | air |  |
| 15 | infinity | 1.3 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -1.6845E-04 | -2.05627E-06 | -1.46955E-08 | -7.83704E-10 |
| 6 | -14.968 | -2.29056E-04 | -5.64948E-06 | 0 | 0 |
| 7 | -0.093 | -2.1047E-04 | -4.02856E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.955 | mm | 0.0318 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.591 | mm | 0.0544 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 22.808 | mm | 0.0912 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 7 elements, 7.955 to 22.81 mm, f/2.77 to 4.9

- lens: US6856467B2/example-1
- source: US6856467B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.955 to 22.81
- f_number: 2.77 to 4.9
- half_field_deg: 29.17 to 11.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.955 to 22.81 mm at f/2.77 to 4.9, with a half field of
29.17 to 11.01 degrees. The table gives 3 positions.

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
| 1 | 7.955 | 2.77 | 29.17 | 19.3 | 7.58 | 3.94 |
| 2 | 13.59 | 3.64 | 18.09 | 9.23 | 15.72 | 2.87 |
| 3 | 22.81 | 4.9 | 11.01 | 2.6 | 26.44 | 3.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.854 | 1.15 | 1.7433 / 49.33 | element 1 |
| 2 | 6.909 | 3.5 | air | asphere |
| 3 | 13.258 | 1.72 | 1.84666 / 23.78 | element 2 |
| 4 | 26.361 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 42.151 | 1.7 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -24.61 | 0.1 | air | asphere |
| 8 | 6.884 | 2.08 | 1.6935 / 53.2 | element 4 |
| 9 | 14.727 | 1.93 | 1.84666 / 23.78 | element 5 |
| 10 | 5.571 | 1.31 | air |  |
| 11 | 172.624 | 1.5 | 1.48749 / 70.23 | element 6 |
| 12 | -16.216 | d12 | air |  |
| 13 | 18.049 | 2.29 | 1.48749 / 70.23 | element 7 |
| 14 | -94.258 | d14 | air |  |
| 15 | infinity | 1.3 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.254 | -1.57068E-04 | -7.03663E-07 | -6.21608E-08 | 8.63731E-11 |
| 6 | -14.647 | -2.81562E-04 | 2.53496E-06 | 0 | 0 |
| 7 | -0.457 | -2.18416E-04 | 3.45777E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.955 | mm | 0.0318 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 13.59 | mm | 0.0544 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22.81 | mm | 0.0912 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

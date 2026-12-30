# Zoom lens, 7 elements, 4.50123 to 12.89931 mm, f/2.5978 to 4.5516

- lens: US6829101B2/example-11
- source: US6829101B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50123 to 12.89931
- f_number: 2.5978 to 4.5516
- half_field_deg: 33.2 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.50123 to 12.89931 mm at f/2.5978 to 4.5516,
with a half field of 33.2 to 12.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.50123 | 2.5978 | 33.2 | 12.83567 | 2.53628 | 0.92173 |
| 2 | 8.6918 | 3.4518 | 18 | 3.766 | 6.64793 | 1.78312 |
| 3 | 12.89931 | 4.5516 | 12.3 | 1.5 | 13.12278 | 0.99896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.8116 | 0.7 | 1.8061 / 40.92 | element 1 |
| 2 | 4.712 | 2 | air | asphere |
| 3 | 8.5819 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 21.0066 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 116.9933 | 1.8 | 1.61772 / 49.81 | element 3, asphere |
| 7 | -3.5 | 0.7 | 1.7725 / 49.6 | element 4 |
| 8 | -6.0042 | 0.15 | air |  |
| 9 | 3.5277 | 1.8 | 1.618 / 63.33 | element 5, asphere |
| 10 | 7 | 0.7 | 1.84666 / 23.78 | element 6 |
| 11 | 2.661 | d11 | air |  |
| 12 | 13.8625 | 1.8 | 1.48749 / 70.23 | element 7 |
| 13 | -18.5488 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.0943E-03 | 3.8208E-05 | -4.1725E-06 |
| 6 | 0 | -1.547E-03 | 1.0295E-04 | -3.2151E-06 |
| 9 | 0 | 5.8224E-04 | -3.5184E-05 | -1.2415E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50123 | mm | 0.018 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 8.6918 | mm | 0.0348 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 12.89931 | mm | 0.0516 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

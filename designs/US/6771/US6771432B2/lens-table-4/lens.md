# Zoom lens, 8 elements, 6.008 to 17.998 mm, f/2.77 to 4.04

- lens: US6771432B2/lens-table-4
- source: US6771432B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.008 to 17.998
- f_number: 2.77 to 4.04
- half_field_deg: 32.6 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.008 to 17.998 mm at
f/2.77 to 4.04, with a half field of 32.6 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.00844 | 2.7659 | 32.6 | 0.80018 | 12.67757 | 6.26991 | 1.70036 | 4.14771 |
| 2 | 10.40337 | 2.9849 | 19.2 | 8.47206 | 5.00686 | 5.19965 | 2.60388 | 4.30945 |
| 3 | 17.9981 | 4.0444 | 11.3 | 12.0793 | 1.39837 | 1.19782 | 9.42234 | 1.49796 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.0016 | 1 | 1.7552 / 27.51 | element 1 |
| 2 | 10.0102 | 2.8 | air |  |
| 3 | infinity | 12 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 23.5519 | 3.1 | 1.72916 / 54.68 | element 2 |
| 6 | -24.7555 | d6 | air |  |
| 7 | -21.9861 | 0.9 | 1.8061 / 40.92 | element 3, asphere |
| 8 | 5.7215 | 0.6 | air | asphere |
| 9 | 7.9386 | 2.5 | 1.7847 / 26.29 | element 4 |
| 10 | -388.5176 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 5.6674 | 4 | 1.7432 / 49.34 | element 5, asphere |
| 13 | -19 | 0.7 | 1.84666 / 23.78 | element 6 |
| 14 | 7.7986 | 0.3 | air |  |
| 15 | 3.8662 | 1 | 1.6935 / 53.21 | element 7, asphere |
| 16 | 3.6817 | d16 | air | asphere |
| 17 | 13.0325 | 2 | 1.48749 / 70.23 | element 8 |
| 18 | 201.0398 | d18 | air |  |
| 19 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.3599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.0496E-04 | -3.4919E-06 | 7.4208E-09 |
| 8 | 0 | -3.6883E-04 | 3.4613E-06 | -9.0209E-07 |
| 12 | 0 | 5.4882E-04 | -1.8282E-05 | 1.6707E-06 |
| 15 | 0 | -8.1049E-03 | -4.3019E-04 | -3.1973E-05 |
| 16 | 0 | -6.4092E-03 | -7.3362E-04 | 2.9898E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00844 | mm | 0.024 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 10.40337 | mm | 0.0416 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 17.9981 | mm | 0.072 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

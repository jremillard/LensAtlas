# Zoom lens, 6 elements, 1 to 2.851 mm, f/2.65 to 4.51

- lens: US6744564B2/example-7
- source: US6744564B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.851
- f_number: 2.65 to 4.51
- half_field_deg: 35.55 to 13.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 1 to 2.851 mm at f/2.65
to 4.51, with a half field of 35.55 to 13.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.65 | 35.55 | 2.98 | 0.56 | 0.2 |
| 2 | 1.923 | 3.5 | 20 | 0.93 | 1.68 | 0.3 |
| 3 | 2.851 | 4.51 | 13.75 | 0.33 | 3.07 | 0.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -220.166 | 0.15 | 1.7725 / 49.6 | element 1 |
| 2 | 1.244 | 0.44 | air | asphere |
| 3 | 2.559 | 0.4 | 1.84666 / 23.78 | element 2 |
| 4 | 6.846 | d4 | air |  |
| 5 | infinity | 0.27 | air | stop |
| 6 | 0.889 | 0.55 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 4.149 | 0.15 | 1.84666 / 23.78 | element 4 |
| 8 | 0.719 | 0.11 | air |  |
| 9 | 2.17 | 0.4 | 1.7725 / 49.6 | element 5 |
| 10 | -8.691 | d10 | air |  |
| 11 | 2.917 | 0.4 | 1.48749 / 70.23 | element 6 |
| 12 | -3.604 | d12 | air |  |
| 13 | infinity | 0.18 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.33 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.18 | air |  |
| 16 | infinity | 0.17 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.559E-02 | 1.8175E-02 | -4.1479E-02 |
| 6 | 0 | -7.6156E-02 | 1.3955E-02 | -2.3422E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 1.923 | mm | 0.00769 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 2.851 | mm | 0.0114 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

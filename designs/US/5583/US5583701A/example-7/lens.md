# Zoom lens, 17 elements, 35.8 to 131.502 mm, f/2.85 to 3.65

- lens: US5583701A/example-7
- source: US5583701A
- example: Example 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.8 to 131.502
- f_number: 2.85 to 3.65
- half_field_deg: 31.14 to 9.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
3 aspheric surfaces. The focal length is 35.8 to 131.502 mm at f/2.85 to 3.65, with a half field of
31.14 to 9.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d23 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.8 | 2.85 | 31.14 | 1.35 | 19.1 | 14.84 | 3.516 | 48.13061 |
| 2 | 68.926 | 3.2 | 17.42 | 8.845 | 9.002 | 6.159 | 27.507 | 48.129013 |
| 3 | 131.502 | 3.65 | 9.34 | 20.031 | 0.95 | 1.2 | 41.517 | 48.132242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 426.2965 | 1.7 | 1.84666 / 23.88 | element 1 |
| 2 | 57.4115 | 1.1687 | air |  |
| 3 | 60.0578 | 9.85 | 1.7352 / 41.08 | element 2 |
| 4 | -154.5275 | 0.11 | air |  |
| 5 | 42.0612 | 6.95 | 1.497 / 81.61 | element 3 |
| 6 | 288.4817 | d6 | air |  |
| 7 | -5606.3662 | 1.5 | 1.7859 / 44.18 | element 4 |
| 8 | 24.7855 | 5.0593 | air | asphere |
| 9 | -85.1616 | 1.4 | 1.7725 / 49.66 | element 5 |
| 10 | 47.6182 | 0.1 | air |  |
| 11 | 36.6708 | 4.35 | 1.84666 / 23.88 | element 6 |
| 12 | -191.0949 | 1.752 | air |  |
| 13 | -44.129 | 1.3 | 1.713 / 53.84 | element 7 |
| 14 | 39.9894 | 0.45 | air |  |
| 15 | 43.1775 | 3.45 | 1.7552 / 27.51 | element 8 |
| 16 | 412.8559 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 66.72 | 3.5 | 1.741 / 52.68 | element 9 |
| 19 | -152.9371 | 0.1 | air |  |
| 20 | 43.8331 | 4.65 | 1.691 / 54.84 | element 10 |
| 21 | -146.794 | 1.323 | air |  |
| 22 | -56.9974 | 1.6 | 1.8061 / 33.27 | element 11 |
| 23 | 62.6732 | d23 | air |  |
| 24 | 33.4907 | 3.35 | 1.741 / 52.68 | element 12 |
| 25 | 79.165 | 1.05 | air |  |
| 26 | 588.8622 | 1.6 | 1.84666 / 23.88 | element 13 |
| 27 | 257.3659 | 0.1 | air | asphere |
| 28 | 63.1372 | 5.5 | 1.744 / 44.73 | element 14 |
| 29 | -52.6101 | 0.1 | air |  |
| 30 | 107.3266 | 1.55 | 1.7552 / 27.51 | element 15 |
| 31 | 28.9435 | d31 | air | asphere |
| 32 | 114.1833 | 4 | 1.48749 / 70.2 | element 16 |
| 33 | -233.9656 | 1.6674 | air |  |
| 34 | -68.8618 | 2.15 | 1.84666 / 23.88 | element 17 |
| 35 | -97.854 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.669E-07 | 1.1314E-09 | -2.2699E-11 | 3.0831E-14 |
| 27 | 0 | 4.4044E-06 | 6.7265E-09 | 1.2711E-12 | -6.084E-15 |
| 31 | 0 | 8.4675E-06 | 1.1036E-08 | -7.8747E-12 | 1.1181E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.8 | mm | 0.143 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 68.926 | mm | 0.276 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 131.502 | mm | 0.526 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

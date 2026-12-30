# Zoom lens, 5 elements, 4.61 to 18.101 mm, f/2.717 to 5.788

- lens: US8760769B2/example-3
- source: US8760769B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 18.101
- f_number: 2.717 to 5.788
- half_field_deg: 31.27 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 5 elements and 8 aspheric
surfaces. The focal length is 4.61 to 18.101 mm at f/2.717 to 5.788, with a half field of 31.27 to
8.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.61 | 2.717 | 31.27 | 1 | 14.5 | 2.92 |
| 2 | 7.266 | 3.396 | 21.07 | 5.226 | 7.318 | 5.876 |
| 3 | 18.101 | 5.788 | 8.79 | 0.997 | 1.777 | 15.646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.519 | 0.9 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 9.086 | 5 | air | asphere |
| 3 | infinity | 11 | 1.713 / 53.9 |  |
| 4 | infinity | d4 | air |  |
| 5 | 14.595 | 1.4 | 1.6142 / 26 | element 2, asphere |
| 6 | -221.684 | 0.65 | air | asphere |
| 7 | -8.49 | 0.68 | 1.618 / 63.4 | element 3 |
| 8 | 18.422 | d8 | air |  |
| 9 | infinity | 0.14 | air | stop |
| 10 | 3.614 | 2.21 | 1.497 / 81.6 | element 4, asphere |
| 11 | -14.898 | 0.07 | air | asphere |
| 12 | 8.288 | 0.72 | 1.6142 / 26 | element 5, asphere |
| 13 | 3.96 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 15 | infinity | 7.1708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3232422 | 2.461558E-04 | -7.424809E-07 | 1.668413E-08 | -1.243675E-10 | 0 | 0 | 0 |
| 2 | -0.05487345 | 8.144623E-05 | 1.871189E-06 | -1.178571E-08 | -1.799687E-11 | -2.409216E-12 | 2.097088E-15 | 0 |
| 5 | -2 | -9.365247E-04 | -4.235107E-05 | -2.385914E-06 | 5.927485E-08 | 7.223636E-09 | -5.353479E-11 | 0 |
| 6 | 0.5 | -1.361759E-03 | -7.293523E-05 | 3.336044E-07 | 1.657809E-07 | 0 | 0 | 0 |
| 10 | -0.7513911 | 1.000158E-03 | -8.289912E-06 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0.7798179 | 0 | -1.600505E-06 | -1.305265E-07 | 4.887785E-08 | 0 | 0 | 0 |
| 12 | -1.5 | 1.072264E-04 | 4.757766E-06 | -1.264428E-06 | -6.033042E-07 | 0 | 0 | 0 |
| 13 | 0.9478743 | 1.695413E-03 | 2.156536E-04 | -8.104906E-06 | -9.909974E-07 | 2.607879E-07 | 1.583277E-08 | -2.014458E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.266 | mm | 0.0291 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18.101 | mm | 0.0724 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.1708 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.1708 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.1708 | mm | 0.046 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.

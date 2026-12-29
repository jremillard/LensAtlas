# Zoom lens, 8 elements, 38.9 to 149.998 mm, f/4.79 to 13.38

- lens: US6327100B1/example-26
- source: US6327100B1
- example: Example 26, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 149.998
- f_number: 4.79 to 13.38
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 9
aspheric surfaces. The focal length is 38.9 to 149.998 mm at f/4.79 to 13.38. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.786 | not given | 0.22966 | 1.26045 | 1.66686 | 13.14006 | 7.144009 |
| 2 | 73.369 | 7.575 | not given | 0.20916 | 10.60613 | 1.64151 | 7.59327 | 26.936291 |
| 3 | 149.998 | 13.38 | not given | 0.14744 | 17.2256 | 1.54087 | 3.58522 | 69.60153 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.4841 | 2.95 | 1.497 / 81.54 | element 1, asphere |
| 2 | 107.1351 | d2 | air |  |
| 3 | 291.1124 | 1.0648 | 1.618 / 63.33 | element 2 |
| 4 | 23.6685 | d4 | air | asphere |
| 5 | -20.9081 | 0.9 | 1.788 / 47.37 | element 3, asphere |
| 6 | 30.8797 | 0.2406 | air |  |
| 7 | infinity | 0.2576 | air | stop |
| 8 | 11.2006 | 1.7272 | 1.59551 / 39.24 | element 4, asphere |
| 9 | 23.4895 | d9 | air | asphere |
| 10 | 10.0875 | 3.45 | 1.51633 / 64.14 | element 5 |
| 11 | -10.151 | 0.1 | air |  |
| 12 | -10.4155 | 0.6426 | 1.8044 / 39.59 | element 6 |
| 13 | -20.5016 | d13 | air | asphere |
| 14 | -10.1853 | 4.1817 | 1.84666 / 23.78 | element 7, asphere |
| 15 | -10.1307 | 0.7029 | air | asphere |
| 16 | -9.9961 | 1.8765 | 1.6968 / 55.53 | element 8, asphere |
| 17 | -85.6799 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.2485E-05 | 4.8108E-07 | 3.5843E-09 | 1.4395E-10 |
| 4 | 0 | 7.3233E-05 | 5.0761E-07 | 1.6623E-08 | 3.1165E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -1.762E-04 | -2.0071E-05 | 4.4917E-07 | -3.9443E-08 |
| 9 | 0 | -3.8193E-04 | -2.1704E-05 | -5.3608E-08 | -1.5986E-08 |
| 13 | 0 | 3.6523E-04 | 5.7051E-06 | 5.8546E-08 | -2.55E-09 |
| 14 | 0 | 6.9325E-05 | 4.5484E-06 | -6.1047E-08 | 4.3884E-10 |
| 15 | 0 | -2.8736E-04 | 9.537E-06 | -8.4693E-08 | 4.1007E-10 |
| 16 | 0 | -3.8125E-04 | 1.0648E-05 | -9.4641E-08 | 4.6459E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 26 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.144 | mm | 0.0286 | printed | lens table of Example 26 in text.md |
| f_2 | focal length | position 2 | 73.369 | mm | 0.293 | printed | lens table of Example 26 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.936 | mm | 0.108 | printed | lens table of Example 26 in text.md |
| f_3 | focal length | position 3 | 149.998 | mm | 0.6 | printed | lens table of Example 26 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.439 | mm | 0.278 | printed | lens table of Example 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

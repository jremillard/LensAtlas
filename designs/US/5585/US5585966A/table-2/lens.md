# Zoom lens, 9 elements, 4.98 to 37.56 mm, f/2.73

- lens: US5585966A/table-2
- source: US5585966A
- example: Table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.98 to 37.56
- f_number: 2.73
- half_field_deg: 32.26 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with vibration reduction function". It
has 9 elements and 2 aspheric surfaces. The focal length is 4.98 to 37.56 mm at f/2.73, with a half
field of 32.26 to 4.51 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.98 | 2.73 | 32.26 | 0.7 | 13.4185 | 5.3 | 0.885816 |
| 2 | 37.56 | 2.73 | 4.51 | 11.77069 | 2.34781 | 5.18893 | 0.996906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.6752 | 1.0185 | 1.80518 / 25.43 | element 1 |
| 2 | 17.2554 | 5.648 | 1.60311 / 60.68 | element 2 |
| 3 | -471.2888 | 0.185 | air |  |
| 4 | 14.6464 | 2.963 | 1.6968 / 55.48 | element 3 |
| 5 | 40.4165 | d5 | air |  |
| 6 | 27.2429 | 0.463 | 1.7725 / 49.68 | element 4 |
| 7 | 5.2483 | 2.5615 | air |  |
| 8 | -9.7628 | 0.463 | 1.6968 / 55.48 | element 5 |
| 9 | 8.3146 | 1.0185 | air |  |
| 10 | 10.9307 | 1.389 | 1.84666 / 23.88 | element 6 |
| 11 | 67.365 | d11 | air |  |
| 12 | 12.7044 | 2.5 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -27.535 | d13 | air |  |
| 14 | 12.9379 | 0.463 | 1.84666 / 23.88 | element 8 |
| 15 | 6.0663 | 0.287 | air |  |
| 16 | 6.9707 | 3.426 | 1.58313 / 59.38 | element 9 |
| 17 | -12.7424 | 6.95 | air | asphere |
| 18 | infinity | 4.9075 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 2.9673 | -3.6411E-04 | -3.6187E-06 | -1.6171E-07 | 1.9847E-09 |
| 17 | -0.1215 | -3.139E-05 | -5.1471E-06 | -2.5317E-07 | -6.9516E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8859 | mm | 0.006 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 37.56 | mm | 0.15 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.997 | mm | 0.0188 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the second and the third lens group, near the third. It does not say at
  what distance, so surface 12 next to it is used.

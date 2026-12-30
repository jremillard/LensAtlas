# Camera lens, 8 elements, 40 mm, f/3.38

- lens: US8395849B2/table-3
- source: US8395849B2
- example: Table 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40
- f_number: 3.38
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 8 elements and 2 aspheric surfaces.
The focal length is 40 mm at f/3.38, with a half field of 20.9 degrees. The table gives it focused
at infinity and at 2 near distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d12 |
|---|---|---|---|
| 1 | infinity | 4.5657 | 1 |
| 2 | 89.041 | 6.3762 | 17.2114 |
| 3 | 52.485 | 5.142 | 35.1276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.2689 | 2 | 1.58887 / 61.15 | element 1 |
| 2 | 19.3667 | 6.7 | air | asphere |
| 3 | 38.4885 | 4 | 1.651 / 56.17 | element 2 |
| 4 | -400.0451 | d4 | air |  |
| 5 | 17.9793 | 4 | 1.717 / 47.93 | element 3 |
| 6 | -21837.618 | 0.23 | air | asphere |
| 7 | 23.0087 | 2 | 1.69895 / 30.13 | element 4 |
| 8 | 13.1885 | 5.16 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | -66.4939 | 0.8 | 1.6727 / 32.11 | element 5 |
| 11 | 26.184 | 4.28 | 1.5168 / 64.1 | element 6 |
| 12 | -19.6382 | d12 | air |  |
| 13 | 556.8819 | 1.7 | 1.53996 / 59.45 | element 7 |
| 14 | 36.3003 | 0.8 | air |  |
| 15 | 82.241 | 3 | 1.762 / 40.11 | element 8 |
| 16 | -250 | 39.557453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.5509 | -2.151E-05 | -1.5098E-07 | 7.776E-10 | -5.8133E-12 |
| 6 | 0 | 2.8988E-05 | 1.6502E-08 | -4.0958E-10 | 1.7684E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.554 | mm | 0.158 | printed | lens table of Table 3 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Table 3 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 12 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.

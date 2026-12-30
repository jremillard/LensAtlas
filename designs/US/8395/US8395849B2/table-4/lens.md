# Camera lens, 8 elements, 40 mm, f/3.24

- lens: US8395849B2/table-4
- source: US8395849B2
- example: Table 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40
- f_number: 3.24
- half_field_deg: 20.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 8 elements and one aspheric surface.
The focal length is 40 mm at f/3.24, with a half field of 20.75 degrees. The table gives it focused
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d12 |
|---|---|---|---|
| 1 | infinity | 11.9639 | 1.2 |
| 2 | 88.55 | 11.6564 | 17.1344 |
| 3 | 48.709 | 11.4549 | 33.1268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.9517 | 0.9 | 1.52249 / 59.73 | element 1 |
| 2 | 17.5347 | 3.31 | air | asphere |
| 3 | 160.2107 | 2.73 | 1.744 / 44.78 | element 2 |
| 4 | -42.212 | d4 | air |  |
| 5 | 35.407 | 5 | 1.744 / 44.78 | element 3 |
| 6 | -39.1498 | 4.18 | air |  |
| 7 | -210.2646 | 2.25 | 1.48749 / 70.41 | element 4 |
| 8 | -20.8349 | 0.9 | 1.74077 / 27.78 | element 5 |
| 9 | 26.6445 | 3.6 | air |  |
| 10 | infinity | 1.65 | air | stop |
| 11 | 438.8641 | 3.71 | 1.744 / 44.78 | element 6 |
| 12 | -26.0822 | d12 | air |  |
| 13 | -107.1341 | 0.9 | 1.51823 / 58.93 | element 7 |
| 14 | 38.3363 | 0.74 | air |  |
| 15 | 108.9497 | 2.86 | 1.744 / 44.78 | element 8 |
| 16 | -83.7148 | 39.57884 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.4363 | -1.4167E-05 | -7.2437E-08 | -2.7986E-10 | -1.5967E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.579 | mm | 0.158 | printed | lens table of Table 4 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Table 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Table 4 in text.md |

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

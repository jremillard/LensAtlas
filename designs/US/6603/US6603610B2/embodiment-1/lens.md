# Camera lens, 9 elements, 31.81 mm, f/1.86

- lens: US6603610B2/embodiment-1
- source: US6603610B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 31.81
- f_number: 1.86
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system". It has 9 elements and
one aspheric surface. The focal length is 31.81 mm at f/1.86, with a half field of 34.8 degrees. The
table gives it focused at infinity and at 2 near distances, to a magnification of -0.16.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d17 |
|---|---|---|---|
| 1 | infinity | 4.33 | 36.93 |
| 2 | 1580.2 | 4.17 | 37.57 |
| 3 | 196.34 | 3.09 | 41.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7 | 4.68 | 1.72916 / 54.7 | element 1 |
| 2 | -5402.519 | 0.1 | air |  |
| 3 | 195.22 | 1.67 | 1.76182 / 26.5 | element 2 |
| 4 | 33.385 | 3.13 | air |  |
| 5 | 93 | 1.3 | 1.618 / 63.4 | element 3 |
| 6 | 23.44 | 12.29 | air |  |
| 7 | 38.68 | 5 | 1.801 / 35 | element 4 |
| 8 | -126.23 | d8 | air |  |
| 9 | -47 | 1.9 | 1.51742 / 52.4 | element 5 |
| 10 | 17.5 | 9.39 | 1.804 / 46.6 | element 6 |
| 11 | -88.8 | 1.2 | air |  |
| 12 | infinity | 7.18 | air | stop in the patent, stop |
| 13 | -19.92 | 1.6 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 36.65 | 4.74 | 1.7275 / 40.3 | 13 in the patent, element 8 |
| 15 | -47.732 | 0.1 | air | 14 in the patent, asphere |
| 16 | 1382.845 | 4.42 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | -24.75 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.023E-05 | 3.84E-08 | -5.333E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.81 | mm | 0.127 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.93 | mm | 0.148 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.02 |  | 0.0006 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.155 |  | 0.0015 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.

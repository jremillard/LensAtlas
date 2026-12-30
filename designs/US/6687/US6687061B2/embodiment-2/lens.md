# Wide-angle lens, 12 elements, 18.5 mm, f/2.9

- lens: US6687061B2/embodiment-2
- source: US6687061B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5
- f_number: 2.9
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 12 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/2.9, with a half field of 50.2 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 3.437 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d9 | d14 |
|---|---|---|---|
| 1 | infinity | 11.162 | 6.207 |
| 2 | 150.09 | 12.13 | 5.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.393 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 15.126 | 5.928 | air |  |
| 3 | 29.221 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 15.552 | 0.2 | 1.527 / 43.7 | element 3 |
| 5 | 12.841 | 5.525 | air | asphere |
| 6 | 69.931 | 3.329 | 1.70756 / 29.8 | element 4 |
| 7 | -149.328 | 0.2 | air |  |
| 8 | 68.952 | 1.3 | 1.72916 / 54.7 | element 5 |
| 9 | 17.461 | d9 | air |  |
| 10 | 30.018 | 5.357 | 1.575 / 41.3 | element 6 |
| 11 | -38.891 | 1.2 | 1.804 / 46.6 | element 7 |
| 12 | 517.706 | 0.2 | air |  |
| 13 | 26.637 | 5 | 1.54814 / 45.8 | element 8 |
| 14 | -44.991 | d14 | air |  |
| 15 | 64.626 | 3.917 | 1.48749 / 70.2 | element 9 |
| 16 | -16.052 | 1.3 | 1.84666 / 23.8 | element 10 |
| 17 | -36.852 | 5.047 | air |  |
| 18 | 203.557 | 1.3 | 1.85 / 40.4 | element 11 |
| 19 | 18.088 | 3.485 | 1.58636 / 60.9 | element 12 |
| 20 | -47.442 | 36.428184 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.287E-05 | -5.973E-08 | -2.137E-10 | -1.626E-12 |
| 20 | 0 | 3.443E-05 | 1.927E-07 | -1.022E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.01 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 9, 14 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the patent prints it as 2.77 in front of surface 15.

# Camera lens, 9 elements, 30.9 mm, f/1.8

- lens: US6560042B2/embodiment-1
- source: US6560042B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.9
- f_number: 1.8
- half_field_deg: 35.3
- magnification: -0.07
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system and a focusing method
thereof". It has 9 elements and one aspheric surface. The focal length is 30.9 mm at f/1.8, with a
half field of 35.3 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.15.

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
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d17 |
|---|---|---|---|
| 1 | infinity | 7.52 | 36.904585 |
| 2 | 433.49 | 6.93 | 39.074585 |
| 3 | 201.75 | 6.15 | 41.474585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.108 | 4.38 | 1.7725 / 49.6 | element 1 |
| 2 | 358.792 | 0.1 | air |  |
| 3 | 76.705 | 1.67 | 1.67003 / 47.3 | element 2 |
| 4 | 17.423 | 7.64 | air |  |
| 5 | 221.262 | 1.5 | 1.618 / 63.4 | element 3 |
| 6 | 48.445 | 5.56 | air |  |
| 7 | 31.497 | 3.99 | 1.834 / 37.2 | element 4 |
| 8 | -927.714 | d8 | air |  |
| 9 | -43.702 | 1.5 | 1.6088 / 36.7 | element 5 |
| 10 | 18 | 8.1 | 1.81 / 47.3 | element 6 |
| 11 | -44.43 | 1.92 | air |  |
| 12 | infinity | 4.85 | air | stop in the patent, stop |
| 13 | -19 | 2.79 | 1.734 / 27.7 | 12 in the patent, element 7 |
| 14 | 152.02 | 2.65 | 1.6935 / 53.2 | 13 in the patent, element 8 |
| 15 | -46.535 | 0.1 | air | 14 in the patent, asphere |
| 16 | -287.024 | 3.84 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | -24.575 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.118E-05 | 2.272E-08 | -2E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.124 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.9 | mm | 0.148 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.07 |  | 0.0007 | printed | lens table of Embodiment 1 in text.md |
| magnification_3 | magnification | position 3 | -0.148 |  | 0.0015 | printed | lens table of Embodiment 1 in text.md |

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

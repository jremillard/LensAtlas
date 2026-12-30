# Wide-angle lens, 13 elements, 18.5 mm, f/2.8

- lens: US6687061B2/embodiment-1
- source: US6687061B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5
- f_number: 2.8
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 13 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/2.8, with a half field of 50.2 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.864 behind surface 15, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d15 |
|---|---|---|---|
| 1 | infinity | 0.666 | 5.214 |
| 2 | 154.03 | 2.26 | 3.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.803 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 15.324 | 4.882 | air |  |
| 3 | 25.892 | 1.2 | 1.7859 / 44.2 | element 2 |
| 4 | 16.668 | 0.2 | 1.527 / 43.7 | element 3 |
| 5 | 13.291 | 4.501 | air | asphere |
| 6 | 30.265 | 5.564 | 1.60729 / 49.2 | element 4 |
| 7 | -52.597 | 1.3 | 1.72916 / 54.7 | element 5 |
| 8 | 14.017 | 6.532 | air |  |
| 9 | 44.558 | 3.894 | 1.68893 / 31.1 | element 6 |
| 10 | -720.528 | d10 | air |  |
| 11 | 25.495 | 3.856 | 1.58144 / 40.7 | element 7 |
| 12 | -26.668 | 1.2 | 1.8061 / 40.9 | element 8 |
| 13 | 54.861 | 0.2 | air |  |
| 14 | 30.162 | 7 | 1.57501 / 41.5 | element 9 |
| 15 | -30.162 | d15 | air |  |
| 16 | 47.873 | 5.354 | 1.618 / 63.4 | element 10 |
| 17 | -14.435 | 0.601 | 1.80518 / 25.4 | element 11 |
| 18 | -139.286 | 1.497 | air |  |
| 19 | 44.022 | 1 | 1.7859 / 44.2 | element 12 |
| 20 | 23.527 | 1.262 | air |  |
| 21 | 485.677 | 2.19 | 1.58636 / 60.9 | element 13 |
| 22 | -25.984 | 36.401149 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 3.965E-08 | -3.151E-08 | -6.41E-10 | 5.66E-13 |
| 22 | 0 | 2.824E-05 | 1.114E-07 | 3.911E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 1 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.0042 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 10, 15 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the patent prints it as 3.35 in front of surface 16.

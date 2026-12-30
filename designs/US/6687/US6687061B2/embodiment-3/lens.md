# Wide-angle lens, 12 elements, 18.5 mm, f/2.8

- lens: US6687061B2/embodiment-3
- source: US6687061B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 12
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

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 12 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/2.8, with a half field of 50.2 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 1.872 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d9 | d14 |
|---|---|---|---|
| 1 | infinity | 10.939 | 4.902 |
| 2 | 149.37 | 11.91 | 3.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.132 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 15.858 | 5.666 | air |  |
| 3 | 30.134 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 16.142 | 0.2 | 1.527 / 43.7 | element 3 |
| 5 | 13.143 | 5.107 | air | asphere |
| 6 | 46.067 | 3.989 | 1.64769 / 33.8 | element 4 |
| 7 | -176.974 | 0.2 | air |  |
| 8 | 76.359 | 1.3 | 1.72916 / 54.7 | element 5 |
| 9 | 16.482 | d9 | air |  |
| 10 | 28.649 | 7 | 1.62004 / 36.3 | element 6 |
| 11 | -31.272 | 1.5 | 1.804 / 46.6 | element 7 |
| 12 | 157.074 | 0.2 | air |  |
| 13 | 25.092 | 5 | 1.51742 / 52.4 | element 8 |
| 14 | -40.407 | d14 | air |  |
| 15 | 38.435 | 4.334 | 1.48749 / 70.2 | element 9 |
| 16 | -16.753 | 1.4 | 1.84666 / 23.8 | element 10 |
| 17 | -41.279 | 4.318 | air |  |
| 18 | -913.378 | 1.3 | 1.834 / 37.2 | element 11 |
| 19 | 23.412 | 0.407 | air |  |
| 20 | 29.213 | 2.906 | 1.58636 / 60.9 | element 12 |
| 21 | -38.108 | 36.401486 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 1.185E-05 | -6.02E-08 | -1.018E-10 | -1.129E-12 |
| 21 | 0 | 3.628E-05 | 1.797E-07 | 8.524E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.01 | printed | lens table of Embodiment 3 in text.md |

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
- Stop: the patent prints it as 3.03 in front of surface 15.

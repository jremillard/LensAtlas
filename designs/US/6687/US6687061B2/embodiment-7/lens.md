# Wide-angle lens, 11 elements, 18.5 mm, f/2.9

- lens: US6687061B2/embodiment-7
- source: US6687061B2
- example: Embodiment 7, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5
- f_number: 2.9
- half_field_deg: 50.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Pentax Corporation from the patent "Wide-angle lens system". It has 11 elements
and 2 aspheric surfaces. The focal length is 18.5 mm at f/2.9, with a half field of 50.3 degrees.
The table gives it focused at infinity and at one near distance, to a magnification of -0.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.445 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | d13 |
|---|---|---|---|
| 1 | infinity | 11.428 | 7.385 |
| 2 | 162.69 | 12.34 | 6.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.017 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 17.129 | 3.986 | air | asphere |
| 3 | 29.675 | 1.4 | 1.804 / 46.6 | element 2 |
| 4 | 16.14 | 4.978 | air |  |
| 5 | 32.243 | 3.262 | 1.70154 / 41.2 | element 3 |
| 6 | 155.305 | 0.268 | air |  |
| 7 | 179.131 | 1.3 | 1.6968 / 55.5 | element 4 |
| 8 | 15.708 | d8 | air |  |
| 9 | 36.669 | 7 | 1.62004 / 36.3 | element 5 |
| 10 | -22.793 | 1.5 | 1.804 / 46.6 | element 6 |
| 11 | -610.631 | 0.2 | air |  |
| 12 | 24.696 | 5 | 1.51742 / 52.4 | element 7 |
| 13 | -42.53 | d13 | air |  |
| 14 | 43.829 | 4.102 | 1.48749 / 70.2 | element 8 |
| 15 | -16.217 | 1.4 | 1.84666 / 23.8 | element 9 |
| 16 | -40.453 | 3.908 | air |  |
| 17 | 496.045 | 1.3 | 1.834 / 37.2 | element 10 |
| 18 | 24.654 | 0.281 | air |  |
| 19 | 30.148 | 3.454 | 1.58636 / 60.9 | element 11 |
| 20 | -38.396 | 36.400741 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 9.35E-06 | -5.683E-09 | -1.503E-11 | -3.274E-14 |
| 20 | 0 | 2.971E-05 | 1.32E-07 | -7.775E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.4 | mm | 0.146 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.1 |  | 0.001 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 13 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- Stop: the patent prints it as 1.94 in front of surface 14.

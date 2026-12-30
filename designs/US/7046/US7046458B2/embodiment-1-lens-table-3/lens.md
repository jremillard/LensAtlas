# Fisheye lens, 11 elements, 1 mm, f/1.23

- lens: US7046458B2/embodiment-1-lens-table-3
- source: US7046458B2
- example: Embodiment 1 lens table 3, in text.md
- type: fisheye lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.23
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Fujinon Corporation from the patent "Fisheye lens and imaging device using it". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.23, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.78 | 1.96 | 1.84988 / 43 | element 1 |
| 2 | 6.88 | 3.25 | air |  |
| 3 | 12.003 | 0.91 | 1.84982 / 43 | element 2 |
| 4 | 5.161 | 3.61 | air |  |
| 5 | -27.302 | 1.03 | 1.85054 / 42.9 | element 3 |
| 6 | 5.513 | 3.27 | 1.8488 / 22.8 | element 4 |
| 7 | -18.439 | 0.12 | air |  |
| 8 | 13.757 | 0.9 | 1.78793 / 49.2 | element 5 |
| 9 | 4.888 | 6.45 | air |  |
| 10 | 9.131 | 2.39 | 1.49999 / 57.5 | element 6 |
| 11 | -8.328 | 0.22 | air |  |
| 12 | -13.778 | 0.63 | 1.84995 / 40.5 | element 7 |
| 13 | 5.69 | 0.96 | air |  |
| 14 | 8.213 | 1.79 | 1.59991 / 38 | element 8 |
| 15 | -10.048 | 1.84 | air |  |
| 16 | infinity | 2.62 | air | stop in the patent, stop |
| 17 | 21.168 | 0.66 | 1.84994 / 22.6 | 16 in the patent, element 9 |
| 18 | 5.51 | 2.78 | 1.57613 / 62.1 | 17 in the patent, element 10 |
| 19 | -11.98 | 0.1 | air | 18 in the patent |
| 20 | 6.968 | 1.61 | 1.73001 / 55 | 19 in the patent, element 11 |
| 21 | -82.089 | 2.72 | air | 20 in the patent |
| 22 | infinity | 3.5 | 1.5168 / 64.2 | 21 in the patent |
| 23 | infinity | 1.105363 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.13 | mm | 0.0245 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

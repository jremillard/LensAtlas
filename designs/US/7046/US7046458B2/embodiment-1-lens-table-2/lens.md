# Fisheye lens, 11 elements, 1 mm, f/1.63

- lens: US7046458B2/embodiment-1-lens-table-2
- source: US7046458B2
- example: Embodiment 1 lens table 2, in text.md
- type: fisheye lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.63
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Fujinon Corporation from the patent "Fisheye lens and imaging device using it". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.63, with a half field
of 92.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.705 | 1.29 | 1.78192 / 49.8 | element 1 |
| 2 | 4.879 | 2.11 | air |  |
| 3 | 8.257 | 0.59 | 1.78479 / 49.5 | element 2 |
| 4 | 3.907 | 2.35 | air |  |
| 5 | -16.035 | 0.53 | 1.72813 / 55.1 | element 3 |
| 6 | 4.429 | 2.13 | air |  |
| 7 | 7.654 | 1.82 | 1.77137 / 28.3 | element 4 |
| 8 | -14.189 | 0.08 | air |  |
| 9 | 12.286 | 0.43 | 1.58108 / 61.9 | element 5 |
| 10 | 4.274 | 2.9 | air |  |
| 11 | 5.081 | 0.78 | 1.51565 / 64.4 | element 6 |
| 12 | 3.146 | 0.23 | air |  |
| 13 | 5.219 | 0.95 | 1.58103 / 51.5 | element 7 |
| 14 | -19.805 | 0.76 | air |  |
| 15 | infinity | 1.35 | air | stop in the patent, stop |
| 16 | 6.35 | 1.22 | 1.60835 / 60.8 | 15 in the patent, element 8 |
| 17 | -5.254 | 0.04 | air | 16 in the patent |
| 18 | -9.325 | 0.32 | 1.83504 / 24.6 | 17 in the patent, element 9 |
| 19 | 4.554 | 0.25 | air | 18 in the patent |
| 20 | 12.709 | 1.14 | 1.68388 / 57.3 | 19 in the patent, element 10 |
| 21 | -8.445 | 0.04 | air | 20 in the patent |
| 22 | 4.413 | 1.09 | 1.68642 / 57.2 | 21 in the patent, element 11 |
| 23 | 167.973 | 0 | air | 22 in the patent |
| 24 | infinity | 1.12 | 1.5168 / 64.2 | 23 in the patent |
| 25 | infinity | 2.889761 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.63 | mm | 0.0145 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

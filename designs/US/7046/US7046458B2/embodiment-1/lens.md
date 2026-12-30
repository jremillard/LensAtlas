# Fisheye lens, 11 elements, 1 mm, f/1.43

- lens: US7046458B2/embodiment-1
- source: US7046458B2
- example: Embodiment 1, in text.md
- type: fisheye lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.43
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Fujinon Corporation from the patent "Fisheye lens and imaging device using it". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.43, with a half field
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
| 1 | 28.772 | 1.4 | 1.80153 / 47.8 | element 1 |
| 2 | 10.153 | 4.05 | air |  |
| 3 | 27.858 | 1.12 | 1.7448 / 53.5 | element 2 |
| 4 | 7.496 | 4.67 | air |  |
| 5 | -784.15 | 0.98 | 1.7244 / 55.3 | element 3 |
| 6 | 8.983 | 3.21 | air |  |
| 7 | 13.228 | 1.95 | 1.8325 / 23.4 | element 4 |
| 8 | -22.319 | 0.09 | air |  |
| 9 | 43.491 | 0.79 | 1.65715 / 58.6 | element 5 |
| 10 | 6.516 | 10.1 | air |  |
| 11 | 11.664 | 0.59 | 1.7896 / 49 | element 6 |
| 12 | 4.526 | 0.4 | air |  |
| 13 | 10.488 | 1.29 | 1.76798 / 34.1 | element 7 |
| 14 | infinity | 1.07 | air |  |
| 15 | infinity | 2.54 | air | stop in the patent, stop |
| 16 | 8.37 | 2.01 | 1.48944 / 65.4 | 15 in the patent, element 8 |
| 17 | -8.165 | 0.09 | air | 16 in the patent |
| 18 | -589.324 | 0.59 | 1.89999 / 26.3 | 17 in the patent, element 9 |
| 19 | 6.659 | 0.41 | air | 18 in the patent |
| 20 | 13.773 | 2.35 | 1.52858 / 63.9 | 19 in the patent, element 10 |
| 21 | -9.534 | 0.08 | air | 20 in the patent |
| 22 | 7.585 | 2.12 | 1.61993 / 60.4 | 21 in the patent, element 11 |
| 23 | -29.097 | 0 | air | 22 in the patent |
| 24 | infinity | 1.75 | 1.5168 / 64.2 | 23 in the patent |
| 25 | infinity | 5.630423 | air | 24 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.78 | mm | 0.0271 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

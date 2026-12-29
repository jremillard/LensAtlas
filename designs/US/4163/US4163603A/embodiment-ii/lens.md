# Camera lens, 11 elements, 100 mm, f/2

- lens: US4163603A/embodiment-ii
- source: US4163603A
- example: Embodiment II, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide-angle photograhic objective". It has 11
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 375.51 | 17.14 | 1.67025 / 57.5 | element 1 |
| 2 | 1909.351 | 0.82 | air |  |
| 3 | 189.796 | 16.33 | 1.77279 / 49.4 | element 2 |
| 4 | 61.633 | 13.67 | air |  |
| 5 | 125.367 | 5.31 | 1.6968 / 55.6 | element 3 |
| 6 | 62.449 | 15.1 | air |  |
| 7 | 246.939 | 28.57 | 1.66755 / 41.9 | element 4 |
| 8 | -2564.49 | 0.41 | air |  |
| 9 | 157.673 | 4.49 | 1.6968 / 55.6 | element 5 |
| 10 | 93.878 | 8.69 | air |  |
| 11 | 124.898 | 32.24 | 1.7495 / 35 | element 6 |
| 12 | -934.694 | 10.82 | air |  |
| 13 | -1846.653 | 16.33 | 1.56384 / 60.8 | element 7 |
| 14 | -93.016 | 19.18 | air |  |
| 15 | -115.51 | 9.8 | 1.74443 / 49.4 | element 8 |
| 16 | -93.878 | 3.27 | 1.80518 / 25.5 | element 9 |
| 17 | 226.122 | 5.71 | air |  |
| 18 | -696.873 | 13.88 | 1.74443 / 49.4 | element 10 |
| 19 | -92.653 | 0.41 | air |  |
| 20 | 612.245 | 15.1 | 1.6968 / 55.6 | element 11 |
| 21 | -191.984 | 157.811977 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

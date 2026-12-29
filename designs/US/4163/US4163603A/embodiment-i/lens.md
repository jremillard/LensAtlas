# Camera lens, 11 elements, 100 mm, f/2

- lens: US4163603A/embodiment-i
- source: US4163603A
- example: Embodiment I, in text.md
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
| 1 | 346.939 | 16.61 | 1.67025 / 57.5 | element 1 |
| 2 | 1632.653 | 0.78 | air |  |
| 3 | 193.878 | 15.84 | 1.77279 / 49.4 | element 2 |
| 4 | 60.943 | 13.27 | air |  |
| 5 | 120.408 | 5.14 | 1.6968 / 55.6 | element 3 |
| 6 | 60.31 | 14.65 | air |  |
| 7 | 239.559 | 27.71 | 1.66755 / 41.9 | element 4 |
| 8 | -2487.845 | 0.41 | air |  |
| 9 | 152.959 | 4.37 | 1.6968 / 55.6 | element 5 |
| 10 | 91.073 | 8.49 | air |  |
| 11 | 121.633 | 29.39 | 1.7495 / 35 | element 6 |
| 12 | -906.759 | 10.49 | air |  |
| 13 | -1791.461 | 15.84 | 1.56384 / 60.8 | element 7 |
| 14 | -90.808 | 18.61 | air |  |
| 15 | -112.057 | 9.51 | 1.74443 / 49.4 | element 8 |
| 16 | -91.073 | 3.18 | 1.80518 / 25.5 | element 9 |
| 17 | 220.816 | 5.55 | air |  |
| 18 | -676.045 | 13.47 | 1.7443 / 49.4 | element 10 |
| 19 | -87.347 | 0.41 | air |  |
| 20 | 808.163 | 14.65 | 1.6968 / 55.6 | element 11 |
| 21 | -190.857 | 157.468667 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

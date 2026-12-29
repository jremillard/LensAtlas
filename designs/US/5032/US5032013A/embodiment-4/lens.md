# Camera lens, 15 elements, 36 mm, f/3.5

- lens: US5032013A/embodiment-4
- source: US5032013A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.5
- half_field_deg: 32.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 36 mm at f/3.5, with a half field of 32.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.856 | 1.4 | 1.80458 / 25.5 | element 1 |
| 2 | 68.12 | 0.41 | air |  |
| 3 | 73.705 | 9.1 | 1.62041 / 60.3 | element 2 |
| 4 | -127.718 | 0.1 | air |  |
| 5 | 40.03 | 4.7 | 1.6228 / 57 | element 3 |
| 6 | 112.956 | 1.49 | air |  |
| 7 | 129.794 | 1.3 | 1.79668 / 45.4 | element 4 |
| 8 | 21.179 | 3 | air |  |
| 9 | 447.353 | 5.2 | 1.80458 / 25.5 | element 5 |
| 10 | -19.155 | 1.4 | 1.79668 / 45.4 | element 6 |
| 11 | 731.585 | 2 | air |  |
| 12 | -26.24 | 1.5 | 1.713 / 54 | element 7 |
| 13 | 19.928 | 3.1 | 1.79631 / 40.9 | element 8 |
| 14 | 307.158 | 18.42 | air |  |
| 15 | 93.587 | 4.6 | 1.5168 / 64.1 | element 9 |
| 16 | -22.108 | 1.1 | air |  |
| 17 | -20.084 | 1.7 | 1.80458 / 25.5 | element 10 |
| 18 | -32.833 | 0.1 | air |  |
| 19 | 28.661 | 4.1 | 1.48749 / 70.2 | element 11 |
| 20 | 52.802 | 14.62 | air |  |
| 21 | 22.829 | 5.6 | 1.58913 / 61.2 | element 12 |
| 22 | 21.457 | 3.7 | air |  |
| 23 | -121.765 | 3 | 1.5168 / 64.1 | element 13 |
| 24 | -34.357 | 0.2 | air |  |
| 25 | 48.139 | 7.8 | 1.56384 / 60.8 | element 14 |
| 26 | -17.863 | 1.4 | 1.79668 / 45.4 | element 15 |
| 27 | -316.954 | 51.62 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

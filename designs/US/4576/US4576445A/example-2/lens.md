# Camera lens, 17 elements, 36 mm, f/3.34

- lens: US4576445A/example-2
- source: US4576445A
- example: Example 2, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.34
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 17 elements with spherical
surfaces only. The focal length is 36 mm at f/3.34.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.162 | 1.1 | 1.86074 / 23 | element 1 |
| 2 | 48.6 | 5.8 | 1.6228 / 57 | element 2 |
| 3 | 791.454 | 0.2 | air |  |
| 4 | 38.5 | 5.2 | 1.62041 / 60.3 | element 3 |
| 5 | 201.163 | 0.346 | air |  |
| 6 | 145 | 0.9 | 1.84042 / 43.3 | element 4 |
| 7 | 17.132 | 4.3 | air |  |
| 8 | -293.874 | 3.2 | 1.80518 / 25.4 | element 5 |
| 9 | -24.2 | 0.9 | 1.78797 / 47.5 | element 6 |
| 10 | 93.157 | 1.3 | air |  |
| 11 | 26 | 1.7 | 1.80518 / 25.4 | element 7 |
| 12 | 34.047 | 15.248 | air |  |
| 13 | -19.458 | 1 | 1.6968 / 55.6 | element 8 |
| 14 | 29.43 | 3.8 | 1.79631 / 41 | element 9 |
| 15 | -45.453 | 7.529 | air |  |
| 16 | 82.943 | 3 | 1.62041 / 60.3 | element 10 |
| 17 | -70.737 | 0.2 | air |  |
| 18 | 69.486 | 5.5 | 1.62299 / 58.2 | element 11 |
| 19 | -23.703 | 0.9 | 1.79504 / 28.6 | element 12 |
| 20 | -77.225 | 0.2 | air |  |
| 21 | 36.035 | 5.2 | 1.62041 / 60.3 | element 13 |
| 22 | -466.547 | 6.4 | air |  |
| 23 | -159 | 4 | 1.87739 / 38.1 | element 14 |
| 24 | 26.496 | 2.4 | air |  |
| 25 | 156.352 | 2.5 | 1.5168 / 64.1 | element 15 |
| 26 | -42.344 | 0.2 | air |  |
| 27 | 40.144 | 5.9 | 1.54814 / 45.9 | element 16 |
| 28 | -20.693 | 1 | 1.79668 / 45.5 | element 17 |
| 29 | -181.842 | 47.561478 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 47.562 | mm | 0.19 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

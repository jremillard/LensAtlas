# Camera lens, 7 elements, 28.63 mm, f/2.8

- lens: US4468100A/example-2
- source: US4468100A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.63
- f_number: 2.8
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle photographic lens".
It has 7 elements with spherical surfaces only. The focal length is 28.63 mm at f/2.8, with a half
field of 37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 1.52 | 1.58913 / 61 | element 1 |
| 2 | 17.006 | 4.53 | air |  |
| 3 | 32 | 1.4 | 1.51633 / 64.1 | element 2 |
| 4 | 14 | 8.55 | air |  |
| 5 | 29.92 | 3.83 | 1.744 / 44.7 | element 3 |
| 6 | -103.398 | 4.36 | air |  |
| 7 | -460 | 4.4 | 1.744 / 44.7 | element 4 |
| 8 | -27.625 | 3.66 | air |  |
| 9 | -18.66 | 3.66 | 1.80518 / 25.4 | element 5 |
| 10 | 56.177 | 1.73 | air |  |
| 11 | -42.69 | 2.4 | 1.6968 / 55.5 | element 6 |
| 12 | -16.75 | 0.1 | air |  |
| 13 | -487.37 | 2.5 | 1.6935 / 53.2 | element 7 |
| 14 | -30.186 | 36.80179 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.63 | mm | 0.115 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.8 | mm | 0.147 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

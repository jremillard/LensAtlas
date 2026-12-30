# Projection lens, 18 elements, 10 mm, f/2.49

- lens: US8976454B2/example-4
- source: US8976454B2
- example: Example 4, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.49
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujifilm Corporation from the patent "Variable-magnification projection optical
system and projection display device". It has 18 elements with spherical surfaces only. The focal
length is 10 mm at f/2.49, with a half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.64515 behind surface 23, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.609 | 4.1518 | 1.51633 / 64.14 | element 1 |
| 2 | 205.8109 | 0.1514 | air |  |
| 3 | 31.8049 | 1.2719 | 1.713 / 53.87 | element 2 |
| 4 | 17.5005 | 4.6255 | air |  |
| 5 | 84.8909 | 1.0902 | 1.618 / 63.33 | element 3 |
| 6 | 21.0943 | 4.3438 | air |  |
| 7 | -64.9333 | 0.8479 | 1.7725 / 49.6 | element 4 |
| 8 | 35.0921 | 6.0713 | air |  |
| 9 | 257.4667 | 1.1568 | 1.62588 / 35.7 | element 5 |
| 10 | 27.8784 | 5.8884 | 1.7432 / 49.34 | element 6 |
| 11 | -34.1683 | 14.009 | air |  |
| 12 | -41.2069 | 0.9388 | 1.48749 / 70.23 | element 7 |
| 13 | 49.3014 | 4.5432 | air |  |
| 14 | -56.2615 | 1.211 | 1.60342 / 38.03 | element 8 |
| 15 | -43.6332 | 22.3053 | air |  |
| 16 | 38.526 | 2.8749 | 1.48749 / 70.23 | element 9 |
| 17 | -139.518 | 0.9084 | air |  |
| 18 | 51.452 | 1.0205 | 1.80518 / 25.42 | element 10 |
| 19 | 28.8501 | 0.4856 | air |  |
| 20 | 34.2926 | 3.0963 | 1.48749 / 70.23 | element 11 |
| 21 | -81.487 | 1.2112 | air |  |
| 22 | 1480.272 | 0.7571 | 1.618 / 63.33 | element 12 |
| 23 | 22.3263 | 5.2903 | air |  |
| 24 | infinity | 1.0107 | air | stop |
| 25 | 26.6157 | 1.8762 | 1.7552 / 27.51 | element 13 |
| 26 | 278.8295 | 19.7493 | air |  |
| 27 | 22.6656 | 0.6057 | 1.804 / 46.57 | element 14 |
| 28 | 16.8399 | 3.8491 | air |  |
| 29 | 40.0569 | 3.2467 | 1.497 / 81.54 | element 15 |
| 30 | -23.1167 | 0.4821 | air |  |
| 31 | -17.675 | 0.5936 | 1.834 / 37.16 | element 16 |
| 32 | 34.2588 | 0.1517 | air |  |
| 33 | 39.7228 | 3.4865 | 1.497 / 81.54 | element 17 |
| 34 | -27.1199 | 0.3025 | air |  |
| 35 | 38.4529 | 4.4873 | 1.497 / 81.54 | element 18 |
| 36 | -21.1982 | 6.4763 | air |  |
| 37 | infinity | 35.2799 | 1.51633 / 64.14 |  |
| 38 | infinity | 0.9085 | 1.50847 / 61.19 |  |
| 39 | infinity | -0.000072 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11, 13, 15, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

# Wide-angle lens, 11 elements, 100 mm, f/2

- lens: US4150872A/example-1
- source: US4150872A
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
wide-angle photographing lens". It has 11 elements with spherical surfaces only. The focal length is
100 mm at f/2, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.525 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.17 | 19.9 | 1.618 / 63.4 | element 1 |
| 2 | 891.67 | 0.49 | air |  |
| 3 | 119.8 | 5.83 | 1.741 / 52.7 | element 2 |
| 4 | 56.08 | 19.47 | air |  |
| 5 | 110.59 | 5.87 | 1.64 / 60.2 | element 3 |
| 6 | 61.82 | 12.23 | air |  |
| 7 | 126.08 | 5.83 | 1.64 / 60.2 | element 4 |
| 8 | 82.04 | 19.85 | air |  |
| 9 | 175.98 | 59.81 | 1.80518 / 25.4 | element 5 |
| 10 | -304.6 | 15.05 | air |  |
| 11 | 1019.49 | 18.88 | 1.67 / 57.4 | element 6 |
| 12 | -127.51 | 0.49 | air |  |
| 13 | -305.85 | 6.6 | 1.80518 / 25.4 | element 7 |
| 14 | 160.93 | 9.37 | air |  |
| 15 | 1239.99 | 5.87 | 1.84666 / 23.9 | element 8 |
| 16 | 187.79 | 24.47 | 1.58313 / 59.4 | element 9 |
| 17 | -113.12 | 0.49 | air |  |
| 18 | -642.38 | 12.19 | 1.713 / 53.9 | element 10 |
| 19 | -223.24 | 0.49 | air |  |
| 20 | -1011 | 10.83 | 1.8061 / 40.9 | element 11 |
| 21 | -324.47 | 178.71761 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 178.71 | mm | 0.715 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the fifth and the sixth lens component. The middle of the
  space is taken.

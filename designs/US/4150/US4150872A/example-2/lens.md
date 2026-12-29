# Wide-angle lens, 11 elements, 100 mm, f/2.8

- lens: US4150872A/example-2
- source: US4150872A
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogyo Kabushiki Kaisha from the patent "Miniature and large aperture
wide-angle photographing lens". It has 11 elements with spherical surfaces only. The focal length is
100 mm at f/2.8, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.28 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 354.16 | 18.54 | 1.6968 / 55.5 | element 1 |
| 2 | 1036.22 | 0.49 | air |  |
| 3 | 120.38 | 5.83 | 1.7725 / 49.7 | element 2 |
| 4 | 58.41 | 20.73 | air |  |
| 5 | 96.61 | 5.87 | 1.618 / 63.4 | element 3 |
| 6 | 58.64 | 11.02 | air |  |
| 7 | 99.73 | 5.83 | 1.618 / 63.4 | element 4 |
| 8 | 59.63 | 23.64 | air |  |
| 9 | 163.63 | 44.85 | 1.80518 / 25.4 | element 5 |
| 10 | -356.38 | 14.56 | air |  |
| 11 | 538.87 | 12.86 | 1.6968 / 55.5 | element 6 |
| 12 | -132.15 | 0.49 | air |  |
| 13 | -428.65 | 19.03 | 1.80518 / 25.4 | element 7 |
| 14 | 142.67 | 5.83 | air |  |
| 15 | 2709.46 | 5.87 | 1.80518 / 25.4 | element 8 |
| 16 | 163.98 | 16.26 | 1.48749 / 70.1 | element 9 |
| 17 | -80.29 | 0.49 | air |  |
| 18 | -123.78 | 6.6 | 1.804 / 46.6 | element 10 |
| 19 | -123.65 | 0.49 | air |  |
| 20 | -22163.88 | 9.71 | 1.79952 / 42.2 | element 11 |
| 21 | -227.99 | 178.499631 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 178.5 | mm | 0.714 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the fifth and the sixth lens component. The middle of the
  space is taken.

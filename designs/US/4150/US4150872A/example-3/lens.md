# Wide-angle lens, 10 elements, 100 mm, f/2.8

- lens: US4150872A/example-3
- source: US4150872A
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 10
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
wide-angle photographing lens". It has 10 elements with spherical surfaces only. The focal length is
100 mm at f/2.8, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.295 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 339.08 | 17.02 | 1.6968 / 55.5 | element 1 |
| 2 | 998.3 | 0.49 | air |  |
| 3 | 119.16 | 5.83 | 1.7725 / 49.7 | element 2 |
| 4 | 57.62 | 19.59 | air |  |
| 5 | 96.47 | 5.88 | 1.618 / 63.4 | element 3 |
| 6 | 59.64 | 11.43 | air |  |
| 7 | 99.04 | 5.83 | 1.618 / 63.4 | element 4 |
| 8 | 61.02 | 25.38 | air |  |
| 9 | 178.13 | 47.21 | 1.80518 / 25.4 | element 5 |
| 10 | -402.91 | 14.59 | air |  |
| 11 | 450.93 | 16 | 1.713 / 53.9 | element 6 |
| 12 | -138.1 | 0.49 | air |  |
| 13 | -472.6 | 17.45 | 1.80518 / 25.4 | element 7 |
| 14 | 141.25 | 5.83 | air |  |
| 15 | 1752.98 | 5.88 | 1.80518 / 25.4 | element 8 |
| 16 | 157.86 | 16.09 | 1.51633 / 64.1 | element 9 |
| 17 | -91.78 | 0.49 | air |  |
| 18 | -784.69 | 13.86 | 1.79952 / 42.2 | element 10 |
| 19 | -168.85 | 178.623848 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 178.62 | mm | 0.714 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the fifth and the sixth lens component. The middle of the
  space is taken.

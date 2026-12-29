# Camera lens, 11 elements, 100 mm, f/2

- lens: US4449793A/embodiment-2
- source: US4449793A
- example: Embodiment 2, in text.md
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

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 11 elements with spherical surfaces only. The focal length is 100 mm at f/2,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.44 | 15.5 | 1.5182 / 59 | element 1 |
| 2 | 849.42 | 0.41 | air |  |
| 3 | 114.14 | 9.96 | 1.618 / 63.4 | element 2 |
| 4 | 54.61 | 24.31 | air |  |
| 5 | 130.46 | 8.65 | 1.618 / 63.4 | element 3 |
| 6 | 58.01 | 17.34 | air |  |
| 7 | 1046.19 | 48.04 | 1.8052 / 25.4 | element 4 |
| 8 | -298.52 | 10 | air |  |
| 9 | 160.59 | 8.88 | 1.8052 / 25.4 | element 5 |
| 10 | 316.29 | 8.5 | air |  |
| 11 | 912.95 | 20.16 | 1.7725 / 49.8 | element 6 |
| 12 | -115.67 | 1.02 | air |  |
| 13 | -174.24 | 8.01 | 1.8052 / 25.4 | element 7 |
| 14 | 143.54 | 10 | air |  |
| 15 | -302.19 | 4.5 | 1.8052 / 25.4 | element 8 |
| 16 | 932.91 | 13 | 1.7425 / 52.5 | element 9 |
| 17 | -114.53 | 20 | air |  |
| 18 | -577.66 | 14 | 1.6968 / 55.5 | element 10 |
| 19 | -140.89 | 0.6 | air |  |
| 20 | 1035.77 | 10 | 1.6968 / 55.5 | element 11 |
| 21 | -536.42 | 151.075113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- The spaces for close focusing: d10 from 8.5 to 4.314, d12 from 1.02 to 5.206, d17 from 20 to
  3.256, d19 from 0.6 to 17.344. The object distance that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.

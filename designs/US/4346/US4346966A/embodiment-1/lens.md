# Camera lens, 10 elements, 100 mm, f/2.8

- lens: US4346966A/embodiment-1
- source: US4346966A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Co., Ltd. from the patent "Compact lens system operable in different
mediums". It has 10 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with
a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 18.23 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.03 | 41.09 | 1.5168 / 64.1 | element 1 |
| 2 | 179.92 | 30 | air |  |
| 3 | 168.11 | 9.85 | 1.6204 / 60.3 | element 2 |
| 4 | 69.13 | 31.19 | air |  |
| 5 | 4993.76 | 16.6 | 1.671 / 51.8 | element 3 |
| 6 | -367.63 | 0.99 | air |  |
| 7 | 86.66 | 8.1 | 1.6204 / 60.3 | element 4 |
| 8 | 43.8 | 36.46 | air |  |
| 9 | 273.25 | 19.38 | 1.67 / 39.2 | element 5 |
| 10 | -42.88 | 20 | 1.5657 / 43 | element 6 |
| 11 | -239.36 | 18.21 | air |  |
| 12 | 554.91 | 19.43 | 1.6204 / 60.3 | element 7 |
| 13 | -86.13 | 8.39 | 1.7618 / 26.6 | element 8 |
| 14 | 179.69 | 10.64 | air |  |
| 15 | -192.35 | 9.65 | 1.708 / 53.2 | element 9 |
| 16 | -83.54 | 0.69 | air |  |
| 17 | 1973.94 | 13 | 1.6214 / 61.3 | element 10 |
| 18 | -124.53 | 150.587048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 150.63 | mm | 0.603 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The setting for use under water: the space after surface 11 is then 9.50.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The lens is given for use in air. Under water the patent changes the space after surface 11 from
  18.21 to 9.50.
- Stop: the table puts the pupil into the space after surface 8, without a distance. The middle of
  the space is taken.

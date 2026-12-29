# Camera lens, 11 elements, 1 mm, f/2

- lens: US4188092A/example-3
- source: US4188092A
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type wide-angle objective lens".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.04075 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5255 | 0.1385 | 1.60311 / 60.7 | element 1 |
| 2 | 12.069 | 0.0081 | air |  |
| 3 | 1.734 | 0.0611 | 1.64769 / 33.8 | element 2 |
| 4 | 0.5646 | 0.2034 | air |  |
| 5 | 1.7074 | 0.0977 | 1.51742 / 52.3 | element 3 |
| 6 | 5.5931 | 0.0774 | air |  |
| 7 | 3.6731 | 0.0407 | 1.60311 / 60.7 | element 4 |
| 8 | 0.6413 | 0.1589 | air |  |
| 9 | 1.416 | 0.1222 | 1.80518 / 25.4 | element 5 |
| 10 | -4.4086 | 0.5701 | 1.60311 / 60.7 | element 6 |
| 11 | 5.0857 | 0.0815 | air |  |
| 12 | 2.828 | 0.1711 | 1.804 / 46.6 | element 7 |
| 13 | -1.0858 | 0.1173 | air |  |
| 14 | -1.1667 | 0.0391 | 1.80518 / 25.4 | element 8 |
| 15 | 1.8444 | 0.054 | air |  |
| 16 | -5.5811 | 0.0407 | 1.80518 / 25.4 | element 9 |
| 17 | 4.0765 | 0.1581 | 1.6968 / 55.5 | element 10 |
| 18 | -0.9331 | 0.0061 | air |  |
| 19 | 6.3838 | 0.11 | 1.7725 / 49.6 | element 11 |
| 20 | -2.3104 | 1.497579 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/2 and a full angle of about 75 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.

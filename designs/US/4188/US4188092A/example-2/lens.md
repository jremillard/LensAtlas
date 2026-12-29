# Camera lens, 10 elements, 1 mm, f/2

- lens: US4188092A/example-2
- source: US4188092A
- example: Example 2, in text.md
- type: camera lens
- elements: 10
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
It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0386 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7125 | 0.1509 | 1.58913 / 61.1 | element 1 |
| 2 | 7.2659 | 0.007 | air |  |
| 3 | 1.4893 | 0.0526 | 1.54869 / 45.6 | element 2 |
| 4 | 0.4495 | 0.1937 | air |  |
| 5 | 0.8255 | 0.0842 | 1.8061 / 40.9 | element 3 |
| 6 | 1.6042 | 0.0681 | air |  |
| 7 | 4.2025 | 0.0351 | 1.59551 / 39.2 | element 4 |
| 8 | 0.5165 | 0.1084 | air |  |
| 9 | 1.9171 | 0.1158 | 1.80518 / 25.4 | element 5 |
| 10 | -1.867 | 0.3538 | 1.54869 / 45.6 | element 6 |
| 11 | infinity | 0.0772 | air |  |
| 12 | 2.6999 | 0.1719 | 1.7725 / 49.6 | element 7 |
| 13 | -0.7704 | 0.0616 | air |  |
| 14 | -0.9343 | 0.0351 | 1.80518 / 25.4 | element 8 |
| 15 | 1.5313 | 0.0766 | air |  |
| 16 | -1.6006 | 0.0807 | 1.6968 / 55.5 | element 9 |
| 17 | -0.8102 | 0.0053 | air |  |
| 18 | 8.2287 | 0.1193 | 1.6968 / 55.5 | element 10 |
| 19 | -1.1918 | 1.287998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives F/2 and a full angle of about 75 degrees for the lenses of this invention,
  not for this table alone.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.

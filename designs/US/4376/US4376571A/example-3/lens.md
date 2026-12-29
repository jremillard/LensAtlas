# Camera lens, 5 elements, 100 mm, f/1.8

- lens: US4376571A/example-3
- source: US4376571A
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 22.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic small size objective". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of
22.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9.686 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.194 | 6.4 | 1.8044 / 39.6 | element 1 |
| 2 | 352.6 | 0.31 | air |  |
| 3 | 36.556 | 7.358 | 1.72916 / 54.7 | element 2 |
| 4 | 79.176 | 5.814 | air |  |
| 5 | 120.979 | 2.171 | 1.7552 / 27.5 | element 3 |
| 6 | 26.078 | 19.372 | air |  |
| 7 | -30.546 | 7.752 | 1.80518 / 25.4 | element 4 |
| 8 | -42.067 | 0.271 | air |  |
| 9 | 484.21 | 7.162 | 1.6779 / 55.3 | element 5 |
| 10 | -50.611 | 70.939088 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the surfaces R6 and R7. The middle of the space is taken.

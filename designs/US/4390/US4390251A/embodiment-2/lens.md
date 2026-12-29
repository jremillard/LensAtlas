# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US4390251A/embodiment-2
- source: US4390251A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic objectives of relatively large
aperture". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0699 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3979 | 0.0465 | 1.72 / 50.2 | element 1 |
| 2 | -3.244 | 0.0029 | air |  |
| 3 | 0.3313 | 0.0445 | 1.6968 / 55.5 | element 2 |
| 4 | 0.7984 | 0.0155 | air |  |
| 5 | 2.0789 | 0.0503 | 1.65016 / 39.4 | element 3 |
| 6 | 0.2798 | 0.1398 | air |  |
| 7 | -0.3058 | 0.0193 | 1.5927 / 35.3 | element 4 |
| 8 | 4.4708 | 0.0905 | 1.6968 / 55.5 | element 5 |
| 9 | -0.4218 | 0.0029 | air |  |
| 10 | -1.5572 | 0.0386 | 1.7725 / 49.6 | element 6 |
| 11 | -0.5834 | 0.823037 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the two lens groups. The middle of the space is taken.

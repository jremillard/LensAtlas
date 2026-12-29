# Camera lens, 5 elements, 1 mm, f/2

- lens: US4407568A/example-2
- source: US4407568A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 28.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture objective with behind the
lens diaphragm". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2,
with a half field of 28.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6676 | 0.08 | 1.7725 / 49.6 | element 1 |
| 2 | 1.3831 | 0.003 | air |  |
| 3 | 0.361 | 0.114 | 1.7725 / 49.6 | element 2 |
| 4 | 0.8351 | 0.022 | air |  |
| 5 | 1.8175 | 0.025 | 1.74077 / 27.8 | element 3 |
| 6 | 0.2741 | 0.133 | air |  |
| 7 | -0.3959 | 0.024 | 1.80518 / 25.4 | element 4 |
| 8 | -0.5236 | 0.0025 | air |  |
| 9 | 2.6985 | 0.063 | 1.72342 / 38 | element 5 |
| 10 | -0.6085 | 0.66103 | air | to the image |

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
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.

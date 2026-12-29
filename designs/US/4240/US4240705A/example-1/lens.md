# Camera lens, 5 elements, 100 mm, f/2.5

- lens: US4240705A/example-1
- source: US4240705A
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Five element photographic objective". It
has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.5, with a half field
of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.915 | 12.98 | 1.757 / 47.9 | element 1 |
| 2 | -895.23 | 9.98 | air |  |
| 3 | -53.799 | 2.63 | 1.62588 / 35.7 | element 2 |
| 4 | 68.239 | 4.05 | air |  |
| 5 | -93.639 | 3.94 | 1.64769 / 33.8 | element 3 |
| 6 | 62.153 | 13.63 | 1.7725 / 49.6 | element 4 |
| 7 | -50.319 | 0.44 | air |  |
| 8 | 301.84 | 5.19 | 1.7859 / 44.2 | element 5 |
| 9 | -301.84 | 87.008836 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 87.32 | mm | 0.349 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Camera lens, 5 elements, 100 mm, f/2.5

- lens: US4240705A/example-3
- source: US4240705A
- example: Example 3, in text.md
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
| 1 | 70.989 | 12.96 | 1.735 / 49.8 | element 1 |
| 2 | -2734 | 12.04 | air |  |
| 3 | -50 | 2.67 | 1.6398 / 34.5 | element 2 |
| 4 | 67.524 | 2.87 | air |  |
| 5 | -236.22 | 4.44 | 1.62004 / 36.3 | element 3 |
| 6 | 53.333 | 15.56 | 1.7725 / 49.6 | element 4 |
| 7 | -51.493 | 0.44 | air |  |
| 8 | 488.89 | 4.2 | 1.7859 / 44.2 | element 5 |
| 9 | -364.83 | 87.794981 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 87.79 | mm | 0.351 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

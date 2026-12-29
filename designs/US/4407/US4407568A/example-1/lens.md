# Camera lens, 5 elements, 1 mm, f/1.92

- lens: US4407568A/example-1
- source: US4407568A
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.92
- half_field_deg: 27.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture objective with behind the
lens diaphragm". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/1.92,
with a half field of 27.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6358 | 0.083 | 1.7725 / 49.6 | element 1 |
| 2 | 1.3917 | 0.002 | air |  |
| 3 | 0.3486 | 0.109 | 1.7725 / 49.6 | element 2 |
| 4 | 0.7814 | 0.016 | air |  |
| 5 | 1.3183 | 0.024 | 1.7552 / 27.5 | element 3 |
| 6 | 0.2607 | 0.136 | air |  |
| 7 | -0.4056 | 0.024 | 1.72342 / 38 | element 4 |
| 8 | -0.6088 | 0.00239 | air |  |
| 9 | 4.1728 | 0.08 | 1.7859 / 44.2 | element 5 |
| 10 | -0.6035 | 0.655731 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.

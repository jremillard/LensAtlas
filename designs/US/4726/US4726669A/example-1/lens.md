# Camera lens, 8 elements, 100 mm, f/2.3

- lens: US4726669A/example-1
- source: US4726669A
- example: Example 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "High relative aperture objective lens system with compound focusing".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.604 | 6.66 | 1.589 | element 1 |
| 2 | -1112.252 | 1.67 | air |  |
| 3 | 34.355 | 7.77 | 1.497 | element 2 |
| 4 | 3149.161 | 0.06 | air |  |
| 5 | infinity | 2.22 | 1.785 / 25.9 | element 3 |
| 6 | 72.824 | 14.99 | air |  |
| 7 | 991.259 | 1.39 | 1.772 / 49.7 | element 4 |
| 8 | 22.317 | 6.11 | air |  |
| 9 | -31.786 | 4.44 | 1.806 / 40.9 | element 5 |
| 10 | -13.67 | 1.39 | 1.772 / 49.7 | element 6 |
| 11 | -36.997 | 9.99 | air |  |
| 12 | 52.449 | 1.39 | 1.728 / 28.4 | element 7 |
| 13 | 28.378 | 3.33 | 1.772 / 49.7 | element 8 |
| 14 | -376.983 | 44.708683 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.79 | mm | 0.179 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

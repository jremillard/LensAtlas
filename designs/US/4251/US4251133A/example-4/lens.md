# Camera lens, 6 elements, 1 mm, f/4

- lens: US4251133A/example-4
- source: US4251133A
- example: Example 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large aperture telephoto-lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/4.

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
| 1 | 0.6209 | 0.0409 | 1.497 / 81.3 | element 1 |
| 2 | -0.422 | 0.0115 | air |  |
| 3 | -0.4043 | 0.0142 | 1.8061 / 40.9 | element 2 |
| 4 | -3.6564 | 0.0129 | air |  |
| 5 | 0.4075 | 0.0335 | 1.497 / 81.3 | element 3 |
| 6 | -2.0231 | 0.2101 | air |  |
| 7 | 0.0969 | 0.0149 | 1.58913 / 61.1 | element 4 |
| 8 | 0.0872 | 0.0575 | air |  |
| 9 | 0.2531 | 0.0122 | 1.5927 / 35.3 | element 5 |
| 10 | -1.8597 | 0.0068 | air |  |
| 11 | -2.8875 | 0.0058 | 1.7725 / 49.6 | element 6 |
| 12 | 0.1843 | 0.388586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.3884 | mm | 0.006 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

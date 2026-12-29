# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4840466A/example-1
- source: US4840466A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 27.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Changeable magnification optical system".
It has 4 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 27.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.71 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.3 | 11.25 | 1.7725 / 49.6 | element 1 |
| 2 | 103.04 | 2.61 | air |  |
| 3 | -167.04 | 4.25 | 1.72151 / 29.2 | element 2 |
| 4 | 30.74 | 3.57 | air |  |
| 5 | 298.96 | 1.86 | 1.58144 / 40.7 | element 3 |
| 6 | 34.29 | 9 | 1.8061 / 40.9 | element 4 |
| 7 | -78.09 | 78.811992 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 75.26 | mm | 0.301 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 78.812). The
  patent means something else, or the number was misread.

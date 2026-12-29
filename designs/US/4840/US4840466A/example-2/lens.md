# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4840466A/example-2
- source: US4840466A
- example: Example 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Changeable magnification optical system".
It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half
field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.16 | 5 | 1.51633 / 64.1 | element 1 |
| 2 | 30.25 | 15.95 | air |  |
| 3 | 49.47 | 16.67 | 1.804 / 46.6 | element 2 |
| 4 | -73.6 | 5.36 | 1.60717 / 40.3 | element 3 |
| 5 | -641.62 | 2.67 | air |  |
| 6 | -102.27 | 4.29 | 1.74077 / 27.8 | element 4 |
| 7 | 58.87 | 3.54 | air |  |
| 8 | -209.65 | 16.67 | 1.804 / 46.6 | element 5 |
| 9 | -47.63 | 88.849499 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 84.67 | mm | 0.339 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 88.8495). The
  patent means something else, or the number was misread.

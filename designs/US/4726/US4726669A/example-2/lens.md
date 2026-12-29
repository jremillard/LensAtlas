# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4726669A/example-2
- source: US4726669A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "High relative aperture objective lens system with compound focusing".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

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
| 1 | 47.39 | 4.74 | 1.589 / 61.2 | element 1 |
| 2 | -1223.349 | 1.75 | air |  |
| 3 | 33.356 | 5.73 | 1.497 / 81.6 | element 2 |
| 4 | 542.893 | 0.05 | air |  |
| 5 | 695.591 | 1.99 | 1.785 / 25.9 | element 3 |
| 6 | 69.594 | 17.51 | air |  |
| 7 | 333.114 | 1.25 | 1.772 / 49.7 | element 4 |
| 8 | 21.85 | 3.49 | air |  |
| 9 | -29.268 | 2.99 | 1.806 / 40.9 | element 5 |
| 10 | -13.321 | 1.25 | 1.772 / 47.9 | element 6 |
| 11 | -33.994 | 11.47 | air |  |
| 12 | 49.284 | 1.25 | 1.728 / 28.4 | element 7 |
| 13 | 30.565 | 2.74 | 1.772 / 49.7 | element 8 |
| 14 | -632.129 | 45.206654 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.78 | mm | 0.159 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 45.2067). The
  patent means something else, or the number was misread.

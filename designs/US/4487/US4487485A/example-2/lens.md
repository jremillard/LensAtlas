# Camera lens, 9 elements, 100 mm, f/2.8

- lens: US4487485A/example-2
- source: US4487485A
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus wide-angle
photographic lens system". It has 9 elements with spherical surfaces only. The focal length is 100
mm at f/2.8, with a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 371.604 | 6.42 | 1.58913 / 61 | element 1 |
| 2 | 4967.735 | 0.22 | air |  |
| 3 | 74.335 | 3.33 | 1.48749 / 70.1 | element 2 |
| 4 | 39.447 | 17.78 | air |  |
| 5 | 147.007 | 2.89 | 1.48749 / 70.1 | element 3 |
| 6 | 46.904 | 20.98 | air |  |
| 7 | 131.647 | 35.56 | 1.72 / 43.7 | element 4 |
| 8 | -1950.662 | 8.82 | air |  |
| 9 | 264.867 | 24.44 | 1.72 / 43.7 | element 5 |
| 10 | -89.404 | 3.84 | air |  |
| 11 | -170.222 | 13.04 | 1.80518 / 25.4 | element 6 |
| 12 | 117.564 | 6.16 | air |  |
| 13 | -194.538 | 5.76 | 1.83481 / 42.7 | element 7 |
| 14 | -79.969 | 0.22 | air |  |
| 15 | -24683 | 2.67 | 1.80518 / 25.4 | element 8 |
| 16 | 203.211 | 10 | 1.804 / 46.6 | element 9 |
| 17 | -194.169 | 136.660103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 136.66 | mm | 0.547 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 136.66). The
  patent means something else, or the number was misread.
- Claim 3 prints the same table with a back focus of 137.8. The value of Example 2, 136.66, follows
  from the table.

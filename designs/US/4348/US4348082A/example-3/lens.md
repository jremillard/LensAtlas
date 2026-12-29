# Camera lens, 13 elements, 36 mm, f/3.4

- lens: US4348082A/example-3
- source: US4348082A
- example: Example 3, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.4
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogalu Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio including wide angle range". It has 13 elements with spherical surfaces only. The focal length
is 36 mm at f/3.4, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.447 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 42.735 | 11.51 | 1.6968 / 55.5 | element 2 |
| 3 | 12975.874 | 0.22 | air |  |
| 4 | 65.482 | 4 | 1.6968 / 55.5 | element 3 |
| 5 | 112.566 | 1.39 | air |  |
| 6 | 150.089 | 1.7 | 1.83481 / 42.7 | element 4 |
| 7 | 23.526 | 5.25 | air |  |
| 8 | -56.15 | 1.39 | 1.6968 / 55.5 | element 5 |
| 9 | 20.948 | 1.92 | air |  |
| 10 | 25.599 | 3.2 | 1.80518 / 25.4 | element 6 |
| 11 | 247.455 | 24.599 | air |  |
| 12 | -55.704 | 2.21 | 1.51454 / 54.7 | element 7 |
| 13 | -45.072 | 0.28 | air |  |
| 14 | 153.54 | 2.42 | 1.60342 / 38 | element 8 |
| 15 | -76.018 | 0.1 | air |  |
| 16 | 23.185 | 3.51 | 1.8061 / 40.9 | element 9 |
| 17 | 274.654 | 1.4 | air |  |
| 18 | -86.426 | 2 | 1.80518 / 25.4 | element 10 |
| 19 | 33.439 | 4.77 | air |  |
| 20 | 153.931 | 1.17 | 1.8061 / 40.9 | element 11 |
| 21 | 20.126 | 5.9 | 1.51633 / 64.1 | element 12 |
| 22 | -26.282 | 0.27 | air |  |
| 23 | -257.963 | 2.35 | 1.64 / 60.1 | element 13 |
| 24 | -103.899 | 55.5682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 71.69 | mm | 0.287 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 55.5682). The
  patent means something else, or the number was misread.

# Zoom lens, 15 elements, 11.34 to 86.31 mm, f/1.25 to 1.94

- lens: US5061051A/example-1
- source: US5061051A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.34 to 86.31
- f_number: 1.25 to 1.94
- half_field_deg: 27.3 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.34 to 86.31 mm at f/1.25 to 1.94, with a half field
of 27.3 to 3.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 11.34 | 1.25 | 27.3 | 1.18 | 30.0237 | 3.6964 | 8.278137 |
| 2 | 86.31 | 1.94 | 3.5 | 30.96 | 3.0437 | 0.8964 | 8.126524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.272 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 48.294 | 8.5 | 1.6968 / 55.5 | element 2 |
| 3 | -241.338 | 0.2 | air |  |
| 4 | 40.997 | 5.2 | 1.713 / 53.9 | element 3 |
| 5 | 123.046 | d5 | air |  |
| 6 | 75.702 | 0.9 | 1.7725 / 49.6 | element 4 |
| 7 | 14.803 | 5.5 | air |  |
| 8 | -20.006 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 20.006 | 3.1 | 1.84666 / 23.8 | element 6 |
| 10 | -293.424 | d10 | air |  |
| 11 | -20.563 | 1 | 1.6968 / 55.5 | element 7 |
| 12 | -187.854 | d12 | air |  |
| 13 | -127.624 | 3.2 | 1.60311 / 60.7 | element 8 |
| 14 | -33.771 | 0.2 | air |  |
| 15 | 459.074 | 5.7 | 1.60311 / 60.7 | element 9 |
| 16 | -30.235 | 3.7 | air |  |
| 17 | 49.673 | 5.3 | 1.713 / 53.9 | element 10 |
| 18 | -74.095 | 2 | air |  |
| 19 | -35.05 | 1.2 | 1.84666 / 23.8 | element 11 |
| 20 | -352.5 | 0.2 | air |  |
| 21 | 26.427 | 4.1 | 1.51633 / 64.1 | element 12 |
| 22 | 81.849 | 13.93 | air |  |
| 23 | 57.744 | 3 | 1.48749 / 70.2 | element 13 |
| 24 | -70.704 | 0.2 | air |  |
| 25 | 24.596 | 1 | 1.834 / 37.2 | element 14 |
| 26 | 11.598 | 2.57 | air |  |
| 27 | 13.649 | 5.8 | 1.51633 / 64.1 | element 15 |
| 28 | -233.203 | 5 | air |  |
| 29 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.34 | mm | 0.0454 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.26 | mm | 0.033 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 86.31 | mm | 0.345 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.26 | mm | 0.0432 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 8.12652). The
  patent means something else, or the number was misread.

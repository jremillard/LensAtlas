# Reproduction lens, 6 elements, 100 mm, f/3.2

- lens: US4773746A/example-5
- source: US4773746A
- example: Example 5, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.2
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.2, with a half field
of 22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.689 | 10.66 | 1.744 / 44.7 | element 1 |
| 2 | 183.557 | 0.25 | air |  |
| 3 | 34.754 | 13.2 | 1.8044 / 39.6 | element 2 |
| 4 | 120.82 | 3.01 | 1.80518 / 25.4 | element 3 |
| 5 | 22.63 | 29.85 | air |  |
| 6 | -24.971 | 3.01 | 1.80518 / 25.4 | element 4 |
| 7 | -41.031 | 1.38 | air |  |
| 8 | -79.866 | 9.92 | 1.7725 / 49.6 | element 5 |
| 9 | -37.185 | 0.25 | air |  |
| 10 | 1015.364 | 9.63 | 1.6779 / 55.3 | element 6 |
| 11 | -97.552 | 48.036801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 58.04 | mm | 0.232 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 48.0368). The
  patent means something else, or the number was misread.

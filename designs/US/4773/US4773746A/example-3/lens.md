# Reproduction lens, 6 elements, 100 mm, f/3.2

- lens: US4773746A/example-3
- source: US4773746A
- example: Example 3, in text.md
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
| 1 | 61.628 | 10.85 | 1.762 / 40.1 | element 1 |
| 2 | 171.81 | 0.25 | air |  |
| 3 | 35.494 | 13.36 | 1.79952 / 42.2 | element 2 |
| 4 | 131.257 | 3.02 | 1.80518 / 25.4 | element 3 |
| 5 | 22.621 | 28.93 | air |  |
| 6 | -24.213 | 3.02 | 1.74077 / 27.8 | element 4 |
| 7 | -40.973 | 0.9 | air |  |
| 8 | -74.569 | 9.49 | 1.7725 / 49.6 | element 5 |
| 9 | -35.56 | 0.25 | air |  |
| 10 | 680.606 | 10.16 | 1.55963 / 61.2 | element 6 |
| 11 | -82.856 | 49.529512 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 59.57 | mm | 0.238 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 49.5295). The
  patent means something else, or the number was misread.

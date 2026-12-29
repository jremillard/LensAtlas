# Projection lens, 5 elements, 100 mm, f/1.3

- lens: US4453178A/example-1
- source: US4453178A
- example: Example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection television
apparatus". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/1.3,
with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132 | 7.76 | 1.589 / 61 | element 1 |
| 2 | 57.8 | 44.7 | air |  |
| 3 | 97.8 | 23.4 | 1.67 / 47.4 | element 2 |
| 4 | -604.4 | 25.8 | air |  |
| 5 | -141.9 | 8.5 | 1.648 / 33.6 | element 3 |
| 6 | 117.5 | 14.2 | air |  |
| 7 | 3060 | 24.9 | 1.589 / 61 | element 4 |
| 8 | -83.6 | 0.09 | air |  |
| 9 | 143.1 | 20.4 | 1.589 / 61 | element 5 |
| 10 | -313.8 | 117.595883 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 117 | mm | 0.468 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 117.596). The
  patent means something else, or the number was misread.

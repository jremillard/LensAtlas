# Converter lens, 10 elements, -102.6 mm, f/2

- lens: US6069736A/table-3
- source: US6069736A
- example: Table 3, in text.md
- type: converter lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -102.6
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Anti-vibration lens
attachment". It has 10 elements with spherical surfaces only. The focal length is -102.6 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.765 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -30 | 2.873 | air |  |
| 3 | 15.842 | 4.194 | 1.7725 / 49.6 | element 2 |
| 4 | -60.915 | 1.1 | 1.6398 / 34.5 | element 3 |
| 5 | 11.218 | 6.398 | air |  |
| 6 | -8.402 | 2.441 | 1.71736 / 29.5 | element 4 |
| 7 | -844.136 | 6.418 | 1.618 / 63.4 | element 5 |
| 8 | -13.682 | 1 | air |  |
| 9 | -272.821 | 4.345 | 1.804 / 46.6 | element 6 |
| 10 | -27.855 | 1 | air |  |
| 11 | infinity | 0 | air | stop in the patent, stop |
| 12 | 30.808 | 7.85 | 1.7725 / 49.6 | 11 in the patent, element 7 |
| 13 | 209.807 | 15.658 | air | 12 in the patent |
| 14 | -28.609 | 4.3 | 1.84666 / 23.8 | 13 in the patent, element 8 |
| 15 | 25.243 | 8.252 | air | 14 in the patent |
| 16 | 129.244 | 7.2 | 1.618 / 63.4 | 15 in the patent, element 9 |
| 17 | -23.629 | 0.761 | air | 16 in the patent |
| 18 | 26.758 | 7.4 | 1.713 / 53.9 | 17 in the patent, element 10 |
| 19 | 202.322 | 0 | air | 18 in the patent |
| 20 | infinity | 3.5 | 1.51633 / 64.1 | 19 in the patent |
| 21 | infinity | 150.362279 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -102.6 | mm | 0.41 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.58 | mm | 0.0823 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 150.362). The
  patent means something else, or the number was misread.

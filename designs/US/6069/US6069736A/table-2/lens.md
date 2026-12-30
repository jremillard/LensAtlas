# Converter lens, 8 elements, -46.53 mm, f/2

- lens: US6069736A/table-2
- source: US6069736A
- example: Table 2, in text.md
- type: converter lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -46.53
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Anti-vibration lens
attachment". It has 8 elements with spherical surfaces only. The focal length is -46.53 mm at f/2.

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
| 1 | -83.104 | 6 | 1.7725 / 49.6 | element 1 |
| 2 | -22.421 | 1.685 | air |  |
| 3 | 18.093 | 5.828 | 1.713 / 53.9 | element 2 |
| 4 | -96.384 | 4.38 | air |  |
| 5 | -25.186 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 18.778 | 14.307 | air |  |
| 7 | -188.045 | 6.3 | 1.734 / 51.5 | element 4 |
| 8 | -26.489 | 2 | air |  |
| 9 | 33.111 | 7.875 | 1.734 / 51.5 | element 5 |
| 10 | 235.056 | 17.884 | air |  |
| 11 | -23.472 | 4.375 | 1.84666 / 23.8 | element 6 |
| 12 | 31.483 | 5.475 | air |  |
| 13 | 120.48 | 7.285 | 1.713 / 53.9 | element 7 |
| 14 | -22.616 | 2.106 | air |  |
| 15 | 28.026 | 7.5 | 1.7725 / 49.6 | element 8 |
| 16 | 103.88 | 5 | air |  |
| 17 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 73.345414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -46.53 | mm | 0.186 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.19 | mm | 0.0608 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 73.3454). The
  patent means something else, or the number was misread.

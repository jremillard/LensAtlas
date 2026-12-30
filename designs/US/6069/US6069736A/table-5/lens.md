# Converter lens, 12 elements, -37.84 mm, f/2

- lens: US6069736A/table-5
- source: US6069736A
- example: Table 5, in text.md
- type: converter lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -37.84
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Anti-vibration lens
attachment". It has 12 elements with spherical surfaces only. The focal length is -37.84 mm at f/2.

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
| 1 | -127.164 | 5 | 1.83481 / 42.7 | element 1 |
| 2 | -17.929 | 1.35 | air |  |
| 3 | 17.608 | 6.84 | 1.6968 / 55.5 | element 2 |
| 4 | -17.608 | 4 | 1.6398 / 34.5 | element 3 |
| 5 | 11.97 | 6 | air |  |
| 6 | -8.19 | 3 | 1.68893 / 31.1 | element 4 |
| 7 | 260 | 5.7 | 1.618 / 63.4 | element 5 |
| 8 | -14.12 | 5.42 | air |  |
| 9 | -139.993 | 3.63 | 1.804 / 46.6 | element 6 |
| 10 | -28.608 | 0.5 | air |  |
| 11 | infinity | 10 | air | stop in the patent, stop |
| 12 | 91.023 | 4.5 | 1.49176 / 57.4 | 11 in the patent, element 7 |
| 13 | -108.95 | 9.749 | air | 12 in the patent |
| 14 | 14.282 | 6.5 | 1.618 / 63.4 | 13 in the patent, element 8 |
| 15 | 39.361 | 3 | 1.53172 / 48.9 | 14 in the patent, element 9 |
| 16 | 9.29 | 6.556 | air | 15 in the patent |
| 17 | -12.024 | 2 | 1.69895 / 30.1 | 16 in the patent, element 10 |
| 18 | 23.167 | 6.558 | 1.618 / 63.4 | 17 in the patent, element 11 |
| 19 | -17.042 | 3.948 | air | 18 in the patent |
| 20 | 33.216 | 4.782 | 1.83481 / 42.7 | 19 in the patent, element 12 |
| 21 | -70.538 | 0 | air | 20 in the patent |
| 22 | infinity | 3.5 | 1.51633 / 64.1 | 21 in the patent |
| 23 | infinity | 67.517416 | air | 22 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -37.84 | mm | 0.151 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.55 | mm | 0.0822 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 67.5174). The
  patent means something else, or the number was misread.

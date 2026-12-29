# Camera lens, 7 elements, 100 mm, f/1.2

- lens: US3975091A/example-2
- source: US3975091A
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle photographic lens".
It has 7 elements with spherical surfaces only. The focal length is 100 mm at f/1.2.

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
| 1 | 103.06 | 18.32 | 1.54869 / 45.6 | element 1 |
| 2 | 242.85 | 0.67 | air |  |
| 3 | 134.42 | 6.66 | 1.51633 / 64.1 | element 2 |
| 4 | 43.13 | 20.29 | air |  |
| 5 | 72.64 | 9.99 | 1.48749 / 70.1 | element 3 |
| 6 | 41.77 | 20.89 | air |  |
| 7 | 94.05 | 24.29 | 1.8061 / 40.8 | element 4 |
| 8 | -117.12 | 7.2 | air |  |
| 9 | -74.42 | 8.76 | 1.80518 / 25.4 | element 5 |
| 10 | 142.21 | 4.06 | air |  |
| 11 | -223.2 | 17.46 | 1.6516 / 58.6 | element 6 |
| 12 | -53.97 | 0.33 | air |  |
| 13 | -339.8 | 12.29 | 1.6516 / 58.6 | element 7 |
| 14 | -86.35 | 124.183375 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.24 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 124.183). The
  patent means something else, or the number was misread.

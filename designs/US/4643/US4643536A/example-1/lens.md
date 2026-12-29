# Converter lens, 4 elements, 100 mm, f/2.8

- lens: US4643536A/example-1
- source: US4643536A
- example: Example 1, in text.md
- type: converter lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 27.57
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Canon Kabushiki Kaisha from the patent "Rear conversion lens". It has 4 elements
with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 27.57
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.565 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.14 | 12.06 | 1.7725 / 49.6 | element 1 |
| 2 | 110.8 | 2.4 | air |  |
| 3 | -177.63 | 5.79 | 1.72151 / 29.2 | element 2 |
| 4 | 29.84 | 3.31 | air |  |
| 5 | 242.93 | 1.88 | 1.58144 / 40.7 | element 3 |
| 6 | 31.81 | 9.65 | 1.8061 / 40.9 | element 4 |
| 7 | -81.83 | 76.774986 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 73.86 | mm | 0.295 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 76.775). The
  patent means something else, or the number was misread.

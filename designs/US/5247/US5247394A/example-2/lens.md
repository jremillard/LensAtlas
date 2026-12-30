# Zoom lens, 8 elements, 79.93 mm, f/5

- lens: US5247394A/example-2
- source: US5247394A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 79.93
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Reading zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 79.93 mm at f/5.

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
| 1 | 102.957 | 4.5 | 1.7432 / 49.3 | element 1 |
| 2 | 540 | 3.64 | air |  |
| 3 | 23.86 | 5.69 | 1.741 / 52.6 | element 2 |
| 4 | 50 | 4.44 | 1.71736 / 29.5 | element 3 |
| 5 | 20.325 | 24.4 | air |  |
| 6 | -14.548 | 2 | 1.6668 / 33.1 | element 4 |
| 7 | -43.733 | 5.26 | 1.7725 / 49.6 | element 5 |
| 8 | -20.16 | 0.1 | air |  |
| 9 | infinity | 3.79 | 1.60717 / 40.3 | element 6 |
| 10 | -65.76 | 1.65 | air |  |
| 11 | -287.519 | 2.48 | 1.80518 / 25.4 | element 7 |
| 12 | 109.125 | 5.94 | 1.6727 / 32.1 | element 8 |
| 13 | -109.125 | 42.347466 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.93 | mm | 0.32 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.2 | mm | 0.217 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 42.3475). The
  patent means something else, or the number was misread.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

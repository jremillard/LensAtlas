# Telephoto lens, 7 elements, 292.9 mm

- lens: US4068929A/embodiment-iv
- source: US4068929A
- example: Embodiment IV, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.9
- f_number: not given
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 292.9 mm, with a half field of 4.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.583 | 21.42 | 1.43387 / 95.1 | element 1 |
| 2 | -174.706 | 14.61 | air |  |
| 3 | -144.791 | 4.03 | 1.7859 / 44.1 | element 2 |
| 4 | -1277.754 | 10.2 | air |  |
| 5 | 220.517 | 16.28 | 1.48749 / 70.1 | element 3 |
| 6 | -711.03 | 85.19 | air |  |
| 7 | 97.188 | 7 | 1.7 / 48 | element 4 |
| 8 | 334.272 | 1 | 1.7552 / 27.5 | element 5 |
| 9 | 141.938 | 5.59 | air |  |
| 10 | 72.375 | 4.5 | 1.72151 / 29.2 | element 6 |
| 11 | 137.114 | 1 | 1.6935 / 53.3 | element 7 |
| 12 | 46.221 | 111.504269 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.9 | mm | 1.17 | printed | lens table of Embodiment IV in text.md |
| bf | paraxial focus from the last surface of the table |  | -210.3 | mm | 0.841 | printed | lens table of Embodiment IV in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 111.504). The
  patent means something else, or the number was misread.

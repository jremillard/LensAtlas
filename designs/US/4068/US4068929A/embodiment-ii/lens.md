# Telephoto lens, 7 elements, 293.9 mm

- lens: US4068929A/embodiment-ii
- source: US4068929A
- example: Embodiment II, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.9
- f_number: not given
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 293.9 mm, with a half field of 4.2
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
| 1 | 102.802 | 25.54 | 1.43387 / 95.1 | element 1 |
| 2 | -176.087 | 13.92 | air |  |
| 3 | -139.762 | 6.06 | 1.7859 / 44.1 | element 2 |
| 4 | 2509.67 | 10.11 | air |  |
| 5 | 159.176 | 15.7 | 1.48749 / 70.1 | element 3 |
| 6 | -995.393 | 70.24 | air |  |
| 7 | 43.254 | 5.5 | 1.7 / 55.3 | element 4 |
| 8 | -149.054 | 1 | air |  |
| 9 | -128.438 | 1 | 1.72151 / 29.2 | element 5 |
| 10 | 122.084 | 1.25 | air |  |
| 11 | 191.375 | 4.5 | 1.72151 / 29.2 | element 6 |
| 12 | -51.161 | 1 | 1.6935 / 53.3 | element 7 |
| 13 | 33.122 | 104.410218 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.9 | mm | 1.18 | printed | lens table of Embodiment II in text.md |
| bf | paraxial focus from the last surface of the table |  | -61.1 | mm | 0.244 | printed | lens table of Embodiment II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 104.41). The
  patent means something else, or the number was misread.

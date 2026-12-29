# Projection lens, 3 elements, 100 mm

- lens: US3936155A/embodiment-2
- source: US3936155A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Heinrich Reichmann from the patent "Three-element projection lenses". It has 3
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 13.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.132 | 2.49 | 1.52249 / 59.48 | element 1 |
| 2 | infinity | 4.52 | air |  |
| 3 | -35.827 | 0.87 | 1.52249 / 59.48 | element 2 |
| 4 | 35.827 | 4.52 | air |  |
| 5 | infinity | 2.49 | 1.52249 / 59.48 | element 3 |
| 6 | -28.132 | 92.673559 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 86.06 | mm | 0.344 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 92.6736). The
  patent means something else, or the number was misread.

# Projection lens, 4 elements, 60.06 mm, f/5.6

- lens: US5278698A/embodiment-4
- source: US5278698A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.06
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 4 elements with spherical surfaces only. The focal length is 60.06 mm at f/5.6.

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
| 1 | 114.377 | 3 | 1.65844 / 50.9 | element 1 |
| 2 | 24.265 | 39.717 | air |  |
| 3 | -128.309 | 4.22 | 1.57845 / 41.5 | element 2 |
| 4 | -38.886 | 56.534 | air |  |
| 5 | 113.633 | 3 | 1.80518 / 25.4 | element 3 |
| 6 | 44.037 | 0.446 | air |  |
| 7 | 44.227 | 9 | 1.51633 / 64.1 | element 4 |
| 8 | -61.205 | 117.045878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.06 | mm | 0.24 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 120.05 | mm | 0.48 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 117.046). The
  patent means something else, or the number was misread.

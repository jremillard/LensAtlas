# Projection lens, 5 elements, 42.03 mm, f/7

- lens: US5278698A/embodiment-6
- source: US5278698A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.03
- f_number: 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements with spherical surfaces only. The focal length is 42.03 mm at f/7.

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
| 1 | 98.398 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | 33.682 | 41.05 | air |  |
| 3 | -247.02 | 3 | 1.7859 / 44.2 | element 2 |
| 4 | 51.52 | 3.195 | air |  |
| 5 | -149.46 | 4.273 | 1.6727 / 32.1 | element 3 |
| 6 | -31.629 | 66.854 | air |  |
| 7 | 102 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 39.262 | 0.95 | air |  |
| 9 | 43.426 | 6.805 | 1.51633 / 64.1 | element 5 |
| 10 | -38.877 | 117.855178 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.03 | mm | 0.168 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 119.96 | mm | 0.48 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 117.855). The
  patent means something else, or the number was misread.

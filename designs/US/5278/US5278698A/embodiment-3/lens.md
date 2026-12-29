# Projection lens, 5 elements, 60.05 mm, f/5.6

- lens: US5278698A/embodiment-3
- source: US5278698A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.05
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements with spherical surfaces only. The focal length is 60.05 mm at f/5.6.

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
| 1 | 57.07 | 3 | 1.65844 / 50.9 | element 1 |
| 2 | 28.897 | 4.794 | air |  |
| 3 | 136.22 | 3 | 1.7859 / 44.2 | element 2 |
| 4 | 40.195 | 33.545 | air |  |
| 5 | 221.915 | 4.39 | 1.54814 / 45.8 | element 3 |
| 6 | -51.531 | 70.475 | air |  |
| 7 | 114.488 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 43.558 | 1.82 | air |  |
| 9 | 47.803 | 9 | 1.51633 / 64.1 | element 5 |
| 10 | -58.64 | 117.041011 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.05 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 120.04 | mm | 0.48 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 117.041). The
  patent means something else, or the number was misread.

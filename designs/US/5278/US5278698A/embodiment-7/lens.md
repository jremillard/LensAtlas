# Projection lens, 6 elements, 42.03 mm, f/4.8

- lens: US5278698A/embodiment-7
- source: US5278698A
- example: Embodiment 7, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.03
- f_number: 4.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements with spherical surfaces only. The focal length is 42.03 mm at f/4.8.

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
| 1 | 119.336 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | 36.603 | 33.144 | air |  |
| 3 | -462.615 | 4 | 1.7859 / 44.2 | element 2 |
| 4 | 61.106 | 2.236 | air |  |
| 5 | -170.162 | 4.882 | 1.7552 / 27.5 | element 3 |
| 6 | -41.891 | 66.662 | air |  |
| 7 | -220.967 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 80.924 | 1.506 | air |  |
| 9 | 103.522 | 6.484 | 1.51633 / 64.1 | element 5 |
| 10 | -59.681 | 0 | air |  |
| 11 | 178.571 | 7.205 | 1.51633 / 64.1 | element 6 |
| 12 | -56.225 | 117.848424 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.03 | mm | 0.168 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 119.95 | mm | 0.48 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 117.848). The
  patent means something else, or the number was misread.

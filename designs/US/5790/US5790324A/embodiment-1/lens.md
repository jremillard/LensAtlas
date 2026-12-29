# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US5790324A/embodiment-1
- source: US5790324A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle photographic lens
system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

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
| 1 | 239.51 | 13.66 | 1.67003 / 47.2 | element 1 |
| 2 | 766.18 | 0.42 | air |  |
| 3 | 125.63 | 13.16 | 1.6228 / 56.91 | element 2 |
| 4 | 41.91 | 21.08 | air |  |
| 5 | 768.32 | 12.79 | 1.63854 / 55.45 | element 3 |
| 6 | 62.12 | 7.08 | air |  |
| 7 | 87.19 | 34.74 | 1.7552 / 27.53 | element 4 |
| 8 | -906.27 | 7.25 | air |  |
| 9 | 165.75 | 14.33 | 1.6968 / 55.46 | element 5 |
| 10 | -81.62 | 31.16 | 1.80518 / 25.46 | element 6 |
| 11 | 160.34 | 6.87 | air |  |
| 12 | -298.33 | 10.12 | 1.72 / 50.34 | element 7 |
| 13 | -72.19 | 0.42 | air |  |
| 14 | -3200.07 | 7.58 | 1.6779 / 55.52 | element 8 |
| 15 | -149.4 | 155.402911 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 155.403). The
  patent means something else, or the number was misread.

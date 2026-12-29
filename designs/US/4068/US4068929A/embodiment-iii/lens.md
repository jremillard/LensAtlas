# Telephoto lens, 7 elements, 293.1 mm

- lens: US4068929A/embodiment-iii
- source: US4068929A
- example: Embodiment III, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.1
- f_number: not given
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "High speed focusing telephoto lens". It
has 7 elements with spherical surfaces only. The focal length is 293.1 mm, with a half field of 4.2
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
| 1 | 128.43 | 21.42 | 1.43387 / 95.1 | element 1 |
| 2 | -174.505 | 14.5 | air |  |
| 3 | -144.731 | 4.03 | 1.7859 / 44.1 | element 2 |
| 4 | -1246.09 | 10.18 | air |  |
| 5 | 220.65 | 16.18 | 1.48749 / 70.1 | element 3 |
| 6 | -735.114 | 86.52 | air |  |
| 7 | 73.523 | 6 | 1.7 / 50.3 | element 4 |
| 8 | 468.658 | 1 | 1.7552 / 27.5 | element 5 |
| 9 | 122.354 | 3.87 | air |  |
| 10 | 82.086 | 4.5 | 1.72151 / 29.2 | element 6 |
| 11 | 385.82 | 1 | 1.6935 / 53.3 | element 7 |
| 12 | 43.986 | 110.762907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.1 | mm | 1.17 | printed | lens table of Embodiment III in text.md |
| bf | paraxial focus from the last surface of the table |  | -151.4 | mm | 0.606 | printed | lens table of Embodiment III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 110.763). The
  patent means something else, or the number was misread.

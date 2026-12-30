# Projection lens, 13 elements, 32.28 mm

- lens: US6583940B2/embodiment-3
- source: US6583940B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Co., Ltd. from the patent "Projection system". It has 13 elements with
spherical surfaces only. The focal length is 32.28 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.274 | 1.9 | 1.713 / 53.93 | element 1 |
| 2 | 23.767 | 4.9 | air |  |
| 3 | 283.526 | 1.7 | 1.713 / 53.93 | element 2 |
| 4 | 38.47 | 4.8 | air |  |
| 5 | -91.051 | 1.7 | 1.713 / 53.93 | element 3 |
| 6 | 68.457 | 0.9 | air |  |
| 7 | 51.78 | 4.6 | 1.744 / 44.93 | element 4 |
| 8 | -50.891 | 3.648 | air |  |
| 9 | -55.047 | 1.7 | 1.76182 / 26.61 | element 5 |
| 10 | 78.453 | 3.8 | 1.713 / 53.93 | element 6 |
| 11 | -40.154 | 0.3 | air |  |
| 12 | 34.181 | 3.5 | 1.713 / 53.93 | element 7 |
| 13 | -533.561 | 0 | air |  |
| 14 | infinity | 8.292 | air |  |
| 15 | infinity | 3 | air | stop |
| 16 | 31.585 | 3 | 1.76182 / 26.61 | element 8 |
| 17 | -88.687 | 1.2 | 1.62041 / 60.29 | element 9 |
| 18 | 42.918 | 0.5 | air |  |
| 19 | infinity | 3.8 | air |  |
| 20 | -83.988 | 1.5 | 1.84666 / 23 | element 10 |
| 21 | 39.9 | 7 | air |  |
| 22 | 63.188 | 2.6 | 1.84666 / 23.78 | element 11 |
| 23 | 25.353 | 4 | air |  |
| 24 | 136.107 | 4.3 | 1.4931 / 83.58 | element 12 |
| 25 | -31.287 | 0.24 | air |  |
| 26 | 31.76 | 5.5 | 1.4931 / 83.58 | element 13 |
| 27 | -82.575 | 7.3 | air |  |
| 28 | infinity | 22 | 1.5168 / 64.2 |  |
| 29 | infinity | 3 | air |  |
| 30 | infinity | 2.75 | 1.50847 / 61.19 |  |
| 31 | infinity | 0.044881 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.28 | mm | 0.129 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.0448811). The
  patent means something else, or the number was misread.

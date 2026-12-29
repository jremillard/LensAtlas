# Projection lens, 7 elements, 28.07 mm, f/3

- lens: US6188522B1/example-10
- source: US6188522B1
- example: Example 10, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.07
- f_number: 3
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projector using the same". It has 7 elements with spherical surfaces only. The focal length is 28.07
mm at f/3, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.5 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.225 | 1.7 | 1.51454 / 54.7 | element 1 |
| 2 | 12.702 | 11.9 | air |  |
| 3 | 58.593 | 3.1 | 1.7725 / 49.62 | element 2 |
| 4 | -116.72 | 1.2 | air |  |
| 5 | -37.82 | 2 | 1.497 / 81.5 | element 3 |
| 6 | 12.676 | 5.6 | 1.50137 / 56.46 | element 4 |
| 7 | -55.012 | 1.3 | air |  |
| 8 | 15.275 | 4 | 1.7495 / 35 | element 5 |
| 9 | -13.366 | 1.5 | 1.76182 / 26.61 | element 6 |
| 10 | 13.209 | 1 | air |  |
| 11 | 629.97 | 2.8 | 1.7945 / 45.39 | element 7 |
| 12 | -24.15 | 34.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.07 | mm | 0.112 | printed | lens table of Example 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 33.8902). The
  patent means something else, or the number was misread.

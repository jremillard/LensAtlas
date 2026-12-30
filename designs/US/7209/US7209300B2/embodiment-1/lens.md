# Camera lens, 10 elements, 8.24 mm, f/1.4

- lens: US7209300B2/embodiment-1
- source: US7209300B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.24
- f_number: 1.4
- half_field_deg: not given
- magnification: -0.031
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Wide-angle lens system". It has 10 elements
with spherical surfaces only. The focal length is 8.24 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 253.55 from surface 1.
- Stop: 3.72 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.944 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 10.452 | 4.63 | air |  |
| 3 | 87.837 | 2.78 | 1.80518 / 25.4 | element 2 |
| 4 | -42.638 | 0.1 | air |  |
| 5 | 38.544 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 10.806 | 6.17 | air |  |
| 7 | 37.244 | 8.01 | 1.8044 / 39.6 | element 4 |
| 8 | -9.598 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | -15.388 | 8.12 | air |  |
| 10 | -8.302 | 1 | 1.6668 / 33 | element 6 |
| 11 | 15.113 | 6.82 | 1.7725 / 49.6 | element 7 |
| 12 | -13.982 | 0.1 | air |  |
| 13 | 72.345 | 1 | 1.84666 / 23.8 | element 8 |
| 14 | 16.246 | 1.4 | air |  |
| 15 | 113.193 | 3.33 | 1.618 / 63.4 | element 9 |
| 16 | -20.498 | 0.1 | air |  |
| 17 | 16.477 | 4 | 1.7725 / 49.6 | element 10 |
| 18 | -218.833 | 1.5 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 20 | infinity | 9.80052 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.54505). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.031, like the distance of the
  image.

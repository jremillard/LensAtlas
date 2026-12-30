# Camera lens, 10 elements, 8.24 mm, f/1.4

- lens: US7209300B2/embodiment-3
- source: US7209300B2
- example: Embodiment 3, in text.md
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

- Object at a distance of 252.921 from surface 1.
- Stop: 3.36 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.514 | 1.53 | 1.7725 / 49.6 | element 1 |
| 2 | 10.902 | 4.55 | air |  |
| 3 | 102.28 | 2.77 | 1.80518 / 25.4 | element 2 |
| 4 | -43.35 | 0.1 | air |  |
| 5 | 33.5 | 1.48 | 1.7725 / 49.6 | element 3 |
| 6 | 10.968 | 6.53 | air |  |
| 7 | 43.58 | 8.01 | 1.8044 / 39.6 | element 4 |
| 8 | -10.075 | 1.04 | 1.84666 / 23.8 | element 5 |
| 9 | -15.658 | 8.25 | air |  |
| 10 | -8.369 | 1 | 1.6668 / 33 | element 6 |
| 11 | 14 | 6.72 | 1.7725 / 49.6 | element 7 |
| 12 | -14.248 | 0.11 | air |  |
| 13 | 69.32 | 1 | 1.84666 / 23.8 | element 8 |
| 14 | 16.256 | 1.44 | air |  |
| 15 | 152.24 | 3.34 | 1.618 / 63.4 | element 9 |
| 16 | -19.85 | 0.1 | air |  |
| 17 | 16.331 | 4.18 | 1.7725 / 49.6 | element 10 |
| 18 | -184.409 | 1.5 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 20 | infinity | 9.79892 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.54354). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.031, like the distance of the
  image.

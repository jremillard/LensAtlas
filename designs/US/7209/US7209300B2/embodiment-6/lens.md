# Camera lens, 10 elements, 8.24 mm, f/1.4

- lens: US7209300B2/embodiment-6
- source: US7209300B2
- example: Embodiment 6, in text.md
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

- Object at a distance of 252.255 from surface 1.
- Stop: 3.67 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.537 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | 12.507 | 4.2 | air |  |
| 3 | 87.408 | 4.33 | 1.84666 / 23.8 | element 2 |
| 4 | -40.49 | 2.96 | air |  |
| 5 | 39.135 | 1 | 1.816 / 46.6 | element 3 |
| 6 | 9.466 | 5.28 | air |  |
| 7 | 19.56 | 1 | 1.80518 / 25.4 | element 4 |
| 8 | 10.12 | 6.55 | 1.72 / 43.7 | element 5 |
| 9 | -14.587 | 8.12 | air |  |
| 10 | -7.375 | 1 | 1.6727 / 32.1 | element 6 |
| 11 | 266.274 | 5.82 | 1.7725 / 49.6 | element 7 |
| 12 | -11.482 | 0.1 | air |  |
| 13 | 195.964 | 1 | 1.84666 / 23.8 | element 8 |
| 14 | 17.093 | 1.09 | air |  |
| 15 | 79.909 | 3.34 | 1.618 / 63.4 | element 9 |
| 16 | -20.55 | 0.1 | air |  |
| 17 | 16.344 | 4.25 | 1.7725 / 49.6 | element 10 |
| 18 | -140.307 | 1.5 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 20 | infinity | 9.80691 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.81 | mm | 0.0392 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.55157). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.031, like the distance of the
  image.

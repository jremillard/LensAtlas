# Camera lens, 10 elements, 8.24 mm, f/1.4

- lens: US7209300B2/embodiment-5
- source: US7209300B2
- example: Embodiment 5, in text.md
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

- Object at a distance of 252.125 from surface 1.
- Stop: 3.72 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.901 | 1.5 | 1.7725 / 49.6 | element 1 |
| 2 | 13.205 | 4.26 | air |  |
| 3 | 121.803 | 4.8 | 1.84666 / 23.8 | element 2 |
| 4 | -36.864 | 2.73 | air |  |
| 5 | 38.333 | 1.75 | 1.816 / 46.6 | element 3 |
| 6 | 9.763 | 5.68 | air |  |
| 7 | 19.658 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 10.795 | 6.3 | 1.72 / 43.7 | element 5 |
| 9 | -15.071 | 8.17 | air |  |
| 10 | -7.664 | 1 | 1.6727 / 32.1 | element 6 |
| 11 | -179.325 | 6.49 | 1.7725 / 49.6 | element 7 |
| 12 | -12.053 | 0.1 | air |  |
| 13 | 192.826 | 1 | 1.84666 / 23.8 | element 8 |
| 14 | 17.71 | 1.08 | air |  |
| 15 | 77.386 | 3.35 | 1.618 / 63.4 | element 9 |
| 16 | -21.137 | 0.1 | air |  |
| 17 | 16.978 | 5.08 | 1.7725 / 49.6 | element 10 |
| 18 | -132.89 | 1.5 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 20 | infinity | 9.8077 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.24 | mm | 0.033 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.81 | mm | 0.0392 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 9.55229). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.031, like the distance of the
  image.

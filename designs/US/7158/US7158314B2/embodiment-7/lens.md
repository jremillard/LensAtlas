# Camera lens, 6 elements, 2.27 mm

- lens: US7158314B2/embodiment-7
- source: US7158314B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Corporation from the patent "Imaging-optical system". It has 6 elements with
spherical surfaces only. The focal length is 2.27 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.827 behind surface 5, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.386 | 1.883 / 40.8 | element 1 |
| 2 | 2.641 | 0.868 | 1.92286 / 18.9 | element 2 |
| 3 | 7.63 | 0.157 | air |  |
| 4 | -55.408 | 0.29 | 1.84666 / 23.8 | element 3 |
| 5 | 9.391 | 0.885 | air |  |
| 6 | -1.799 | 1.303 | 1.7725 / 49.6 | element 4 |
| 7 | -1.563 | 1.296 | air |  |
| 8 | 22.265 | 0.482 | 1.92286 / 18.9 | element 5 |
| 9 | 4.783 | 1.321 | 1.7725 / 49.6 | element 6 |
| 10 | -3.791 | 2.594 | air |  |
| 11 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 12 | infinity | -0.352337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -0.352337). The
  patent means something else, or the number was misread.

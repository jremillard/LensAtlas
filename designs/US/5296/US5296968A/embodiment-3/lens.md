# Camera lens, 8 elements, 17.8 mm, f/1.63

- lens: US5296968A/embodiment-3
- source: US5296968A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.8
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 17.8 mm at f/1.63.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.466 | 1.3 | 1.84666 / 23.83 | element 1 |
| 2 | 18.584 | 1.2 | air |  |
| 3 | 22.04 | 4.6 | 1.7725 / 49.77 | element 2 |
| 4 | -203.157 | 10.688 | air |  |
| 5 | 440.748 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.122 | 1.7 | air |  |
| 7 | 8.415 | 2.4 | 1.84666 / 23.8 | element 4 |
| 8 | 9.922 | 2.8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 9.298 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | -44.119 | 2.2 | air |  |
| 12 | -10.315 | 3.4 | 1.84666 / 23.8 | element 6 |
| 13 | 11.873 | 0.8 | air |  |
| 14 | 91.68 | 3.5 | 1.7725 / 49.77 | element 7 |
| 15 | -10.432 | 0.1 | air |  |
| 16 | 10.076 | 3.6 | 1.7725 / 49.77 | element 8 |
| 17 | 36.475 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.606888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

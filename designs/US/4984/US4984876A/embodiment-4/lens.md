# Camera lens, 8 elements, 17.8 mm, f/1.63

- lens: US4984876A/embodiment-4
- source: US4984876A
- example: Embodiment 4, in text.md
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
| 1 | 25.958 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 17.704 | 1.2 | air |  |
| 3 | 21.399 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | -111.598 | 10.38 | air |  |
| 5 | -760.919 | 1 | 1.713 / 53.93 | element 3 |
| 6 | 8.274 | 1.7 | air |  |
| 7 | 8.643 | 2.4 | 1.84666 / 23.8 | element 4 |
| 8 | 10.57 | 2.8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 9.74 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | -37.466 | 2.1 | air |  |
| 12 | -10.765 | 3.2 | 1.84666 / 23.8 | element 6 |
| 13 | 12.107 | 0.8 | air |  |
| 14 | 233.851 | 3.5 | 1.7725 / 49.77 | element 7 |
| 15 | -10.402 | 0.1 | air |  |
| 16 | 10.03 | 3.6 | 1.7725 / 49.77 | element 8 |
| 17 | 32.993 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 64.12 |  |
| 19 | infinity | 0.235585 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

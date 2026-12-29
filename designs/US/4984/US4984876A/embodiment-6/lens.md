# Camera lens, 8 elements, 24.6 mm, f/1.63

- lens: US4984876A/embodiment-6
- source: US4984876A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.6
- f_number: 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 24.6 mm at f/1.63.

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
| 1 | 28.367 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 18.677 | 1.2 | air |  |
| 3 | 21.798 | 4.6 | 1.713 / 53.93 | element 2 |
| 4 | -103.356 | 13.504 | air |  |
| 5 | -67.611 | 1 | 1.713 / 53.93 | element 3 |
| 6 | 9.766 | 1.7 | air |  |
| 7 | 9.581 | 2.3 | 1.84666 / 23.8 | element 4 |
| 8 | 11.184 | 3.2 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.9 | 3.5 | 1.78831 / 47.32 | element 5 |
| 11 | -53.032 | 2.9 | air |  |
| 12 | -11.953 | 4.3 | 1.84666 / 23.8 | element 6 |
| 13 | 13.464 | 0.8 | air |  |
| 14 | 64.746 | 3.1 | 1.78831 / 47.32 | element 7 |
| 15 | -13.641 | 0.1 | air |  |
| 16 | 12.387 | 3 | 1.78831 / 47.32 | element 8 |
| 17 | 52.57 | 2 | air |  |
| 18 | infinity | 8.6 | 1.5168 / 61.12 |  |
| 19 | infinity | 2.852468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.6 | mm | 0.0984 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

# Camera lens, 6 elements, 100 mm, f/2

- lens: US4444473A/embodiment-7
- source: US4444473A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Gauss type lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.315 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.11 | 7.99 | 1.72 / 50.3 | element 1 |
| 2 | 551.78 | 0.31 | air |  |
| 3 | 39.19 | 8.71 | 1.72 / 50.3 | element 2 |
| 4 | 65.38 | 1.75 | air |  |
| 5 | 108.94 | 3.08 | 1.683 / 32.1 | element 3 |
| 6 | 28.44 | 22.63 | air |  |
| 7 | -31.84 | 4.18 | 1.6545 / 33.9 | element 4 |
| 8 | 316.62 | 8.76 | 1.72 / 52.1 | element 5 |
| 9 | -42.36 | 0.31 | air |  |
| 10 | infinity | 5.69 | 1.744 / 44.9 | element 6 |
| 11 | -76.86 | 71.957433 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 71.96 | mm | 0.288 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: as in every Gauss type lens it is between the two hollow surfaces. The middle of the space
  is taken.

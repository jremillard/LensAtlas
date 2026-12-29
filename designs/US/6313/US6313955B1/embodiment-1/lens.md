# Camera lens, 7 elements, 147 mm, f/2.9

- lens: US6313955B1/embodiment-1
- source: US6313955B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 147
- f_number: 2.9
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Rear-focusing telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 147 mm at f/2.9, with a
half field of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.699 | 9.24 | 1.72916 / 54.7 | element 1 |
| 2 | 347.419 | 0.2 | air |  |
| 3 | 49.145 | 6.31 | 1.618 / 63.4 | element 2 |
| 4 | 75.376 | 6.16 | air |  |
| 5 | 212.17 | 3 | 1.6668 / 33 | element 3 |
| 6 | 34.71 | 8.02 | air |  |
| 7 | infinity | 28.65 | air | stop in the patent, stop |
| 8 | 62.065 | 3.93 | 1.804 / 46.6 | 7 in the patent, element 4 |
| 9 | 283.42 | 1.23 | air | 8 in the patent |
| 10 | -159.424 | 2.5 | 1.64769 / 33.8 | 9 in the patent, element 5 |
| 11 | 62.995 | 4.18 | air | 10 in the patent |
| 12 | -59.068 | 3.18 | 1.84666 / 23.8 | 11 in the patent, element 6 |
| 13 | -72.798 | 6.13 | air | 12 in the patent |
| 14 | 444.298 | 5.09 | 1.834 / 37.2 | 13 in the patent, element 7 |
| 15 | -86.179 | 77.020589 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 147 | mm | 0.588 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.08 | mm | 0.308 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface stop of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

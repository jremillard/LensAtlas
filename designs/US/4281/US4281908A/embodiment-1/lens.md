# Camera lens, 4 elements, 100 mm

- lens: US4281908A/embodiment-1
- source: US4281908A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Tesser type objective lens system
having a rear aperture stop". It has 4 elements with spherical surfaces only. The focal length is
100 mm, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.04 | 8 | 1.7885 / 45.7 | element 1 |
| 2 | 100.9 | 2.5 | air |  |
| 3 | -220.3 | 7.5 | 1.6727 / 32.2 | element 2 |
| 4 | 29.53 | 3.5 | air |  |
| 5 | 203 | 3 | 1.6477 / 33.9 | element 3 |
| 6 | 28.3 | 11 | 1.805 / 41 | element 4 |
| 7 | -86.43 | 80.000744 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

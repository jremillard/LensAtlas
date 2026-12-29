# Camera lens, 5 elements, 100 mm, f/1.7

- lens: US4671626A/embodiment-20
- source: US4671626A
- example: Embodiment 20, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and one aspheric surface. The focal length is 100 mm at f/1.7, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.18 | 8.77 | 1.807 / 39.71 | element 1 |
| 2 | 324.122 | 0.31 | air |  |
| 3 | 43.006 | 7.46 | 1.7725 / 49.77 | element 2 |
| 4 | 57.152 | 3.99 | air |  |
| 5 | 230.214 | 2 | 1.75 / 25.14 | element 3 |
| 6 | 28.761 | 22.95 | air |  |
| 7 | -25.987 | 5.56 | 1.5916 / 30.9 | element 4 |
| 8 | -32.172 | 0.31 | air | asphere |
| 9 | 318.774 | 8.68 | 1.618 / 63.45 | element 5 |
| 10 | -49.049 | 71.705044 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.6056336E-07 | 6.0562006E-11 | -3.3099209E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Asphere: the text does not show the formula. The powers follow from the size of the numbers: a,
  which is 0, would be the r² term.

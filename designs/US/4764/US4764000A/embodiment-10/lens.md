# Camera lens, 10 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-10
- source: US4764000A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2.83
- half_field_deg: not given
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 10 elements with spherical surfaces only. The focal length
is 100 mm at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 258.364 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 342.425 | 3.7 | 1.58913 / 61.11 | element 1 |
| 2 | -151.492 | 0.15 | air |  |
| 3 | 36.925 | 5.5 | 1.6968 / 56.47 | element 2 |
| 4 | 170.158 | 0.15 | air |  |
| 5 | 28.844 | 5.3 | 1.72 / 50.31 | element 3 |
| 6 | 160.89 | 0.35 | air |  |
| 7 | 233.478 | 2.5 | 1.80741 / 31.59 | element 4 |
| 8 | 21.069 | 6 | air |  |
| 9 | -194.459 | 1.5 | 1.7725 / 49.77 | element 5 |
| 10 | 62.842 | 8 | air |  |
| 11 | -34.816 | 3.5 | 1.67339 / 29.25 | element 6 |
| 12 | -23.916 | 1.56 | air |  |
| 13 | -21.561 | 3 | 1.7725 / 49.77 | element 7 |
| 14 | -26.074 | 22 | air |  |
| 15 | -25.404 | 2.5 | 1.80741 / 31.59 | element 8 |
| 16 | -39.307 | 0.15 | air |  |
| 17 | -73.144 | 3.5 | 1.5168 / 64.12 | element 9 |
| 18 | -31.941 | 0.15 | air |  |
| 19 | 65.787 | 3 | 1.5168 / 64.12 | element 10 |
| 20 | 607.223 | 87.4411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.

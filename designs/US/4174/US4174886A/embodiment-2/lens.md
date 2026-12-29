# Camera lens, 8 elements, 100 mm, f/2

- lens: US4174886A/embodiment-2
- source: US4174886A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto lens system".
It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field
of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.52 | 4.13 | 1.5688 / 56 | element 1 |
| 2 | 48.443 | 34.94 | air |  |
| 3 | 110.406 | 26.08 | 1.7725 / 50.1 | element 2 |
| 4 | -67.66 | 4.37 | 1.6172 / 54.1 | element 3 |
| 5 | -263.527 | 0.33 | air |  |
| 6 | 84.689 | 8.05 | 1.757 / 48 | element 4 |
| 7 | 105.198 | 14.78 | air |  |
| 8 | -134.436 | 9.45 | 1.6997 / 34.8 | element 5 |
| 9 | 97.667 | 6.4 | air |  |
| 10 | -234.924 | 3 | 1.8052 / 25.2 | element 6 |
| 11 | 92.306 | 15 | 1.757 / 48 | element 7 |
| 12 | -75.752 | 0.33 | air |  |
| 13 | 4870.89 | 8.08 | 1.7856 / 43 | element 8 |
| 14 | -140.806 | 105.640319 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

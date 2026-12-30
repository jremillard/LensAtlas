# Camera lens, 9 elements, 100.48 mm, f/2.8

- lens: US4770516A/example-6
- source: US4770516A
- example: Example 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.48
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system capable
of closeup shooting". It has 9 elements with spherical surfaces only. The focal length is 100.48 mm
at f/2.8, with a half field of 12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.504 | 4.021 | 1.804 / 46.6 | element 1 |
| 2 | -9446.37 | 0.15 | air |  |
| 3 | 34.697 | 3.307 | 1.83481 / 42.7 | element 2 |
| 4 | 61.586 | 4.849 | air |  |
| 5 | 166.095 | 1.5 | 1.76182 / 26.6 | element 3 |
| 6 | 28.381 | 9.331 | air |  |
| 7 | -27.285 | 1.8 | 1.74077 / 27.8 | element 4 |
| 8 | -161.506 | 4.939 | 1.834 / 37.2 | element 5 |
| 9 | -35.702 | 0.15 | air |  |
| 10 | 206.844 | 3.7 | 1.804 / 46.6 | element 6 |
| 11 | -75.061 | 0.806 | air |  |
| 12 | -392.189 | 3 | 1.84666 / 23.9 | element 7 |
| 13 | -80.499 | 3.717 | air |  |
| 14 | -79.786 | 1.5 | 1.883 / 40.8 | element 8 |
| 15 | 44.076 | 13.382 | air |  |
| 16 | 61.272 | 4.799 | 1.713 / 53.8 | element 9 |
| 17 | -576.557 | 53.772429 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.48 | mm | 0.402 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 53.77 | mm | 0.215 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

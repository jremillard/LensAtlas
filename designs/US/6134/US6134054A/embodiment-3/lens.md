# Camera lens, 4 elements, 1808.05 mm, f/12.1

- lens: US6134054A/embodiment-3
- source: US6134054A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1808.05
- f_number: 12.1
- half_field_deg: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Monochromatic image forming
optical system and monochromatic filtering optical system". It has 4 elements with spherical
surfaces only. The focal length is 1808.05 mm at f/12.1, with a half field of 0.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1070 | 25 | 1.51633 / 64.1 | element 1 |
| 2 | -643.674 | 2 | air |  |
| 3 | -647.7 | 21 | 1.62004 / 36.3 | element 2 |
| 4 | -2717.914 | 1615.07 | air |  |
| 5 | infinity | 1.5 | 1.51633 / 64.1 | element 3 |
| 6 | 82.61 | 10 | air |  |
| 7 | infinity | 20 | 1.51633 / 64.1 |  |
| 8 | infinity | 10 | air |  |
| 9 | 82.61 | 4 | 1.51633 / 64.1 | element 4 |
| 10 | infinity | 153.690786 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1808.05 | mm | 7.23 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 154.64 | mm | 0.904 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 153.691). The
  patent means something else, or the number was misread.

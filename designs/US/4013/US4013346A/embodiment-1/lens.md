# Reproduction lens, 8 elements, 100 mm, f/3.5

- lens: US4013346A/embodiment-1
- source: US4013346A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.258 | 6.48 | 1.6385 / 55.4 | element 1 |
| 2 | 377.42 | 0.648 | air |  |
| 3 | 38.492 | 7.776 | 1.6385 / 55.4 | element 2 |
| 4 | 100.624 | 0.648 | air |  |
| 5 | 37.705 | 5.832 | 1.6385 / 55.4 | element 3 |
| 6 | 53.286 | 0.194 | air |  |
| 7 | 35.748 | 4.536 | 1.5688 / 56.1 | element 4 |
| 8 | 77.632 | 2.592 | 1.783 / 36.2 | element 5 |
| 9 | 19.134 | 23.328 | air |  |
| 10 | -17.102 | 2.592 | 1.74 / 28.3 | element 6 |
| 11 | -31.184 | 0.324 | air |  |
| 12 | -43.917 | 6.48 | 1.651 / 56.2 | element 7 |
| 13 | -24.847 | 0.194 | air |  |
| 14 | -78.162 | 7.77 | 1.651 / 56.2 | element 8 |
| 15 | -37.016 | 48.438836 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | -55.5 | mm | 0.222 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 48.4388). The
  patent means something else, or the number was misread.

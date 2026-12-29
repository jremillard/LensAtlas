# Reproduction lens, 8 elements, 100 mm, f/3.5

- lens: US4013346A/embodiment-3
- source: US4013346A
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 21
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.639 | 7.216 | 1.6516 / 58.7 | element 1 |
| 2 | 91.418 | 0.656 | air |  |
| 3 | 48.988 | 7.216 | 1.6516 / 58.7 | element 2 |
| 4 | 81.826 | 0.656 | air |  |
| 5 | 37.383 | 6.56 | 1.6516 / 58.7 | element 3 |
| 6 | 63.002 | 0.787 | air |  |
| 7 | 38.089 | 2.624 | 1.834 / 37.2 | element 4 |
| 8 | 20.538 | 24.272 | air |  |
| 9 | -16.893 | 2.624 | 1.74 / 31.7 | element 5 |
| 10 | -58.531 | 5.248 | 1.67 / 57.3 | element 6 |
| 11 | -28.444 | 0.328 | air |  |
| 12 | -52.325 | 5.248 | 1.6935 / 53.3 | element 7 |
| 13 | -29.557 | 0.328 | air |  |
| 14 | -76.464 | 6.56 | 1.6935 / 53.3 | element 8 |
| 15 | -43.464 | 55.055885 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | -33 | mm | 0.132 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 55.0559). The
  patent means something else, or the number was misread.

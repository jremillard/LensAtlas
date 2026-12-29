# Reproduction lens, 8 elements, 100 mm, f/3.5

- lens: US4013346A/embodiment-4
- source: US4013346A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.528 | 6.74 | 1.64 / 60.3 | element 1 |
| 2 | 148.306 | 0.674 | air |  |
| 3 | 45.92 | 7.414 | 1.64 / 60.3 | element 2 |
| 4 | 100.742 | 0.674 | air |  |
| 5 | 33.882 | 7.414 | 1.5927 / 35.3 | element 3 |
| 6 | 65.844 | 2.696 | 1.8052 / 25.4 | element 4 |
| 7 | 48.492 | 0.337 | air |  |
| 8 | 37.885 | 2.696 | 1.7618 / 26.6 | element 5 |
| 9 | 18.381 | 24.938 | air |  |
| 10 | -18.085 | 2.696 | 1.7618 / 26.6 | element 6 |
| 11 | -30.695 | 0.337 | air |  |
| 12 | -43.975 | 7.414 | 1.6779 / 53.4 | element 7 |
| 13 | -25.074 | 0.202 | air |  |
| 14 | -86.225 | 7.414 | 1.6779 / 53.4 | element 8 |
| 15 | -43.268 | 46.070256 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | -49.9 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 46.0703). The
  patent means something else, or the number was misread.

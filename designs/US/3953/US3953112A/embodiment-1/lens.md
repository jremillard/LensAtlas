# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US3953112A/embodiment-1
- source: US3953112A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Behind-stop type compact photographic
lens system". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.5,
with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3272 | 0.096 | 1.7859 / 44.24 | element 1 |
| 2 | 0.82 | 0.032 | air |  |
| 3 | -1.3518 | 0.028 | 1.6727 / 32.1 | element 2 |
| 4 | 0.3201 | 0.052 | air |  |
| 5 | 0.9076 | 0.072 | 1.72 / 50.36 | element 3 |
| 6 | -0.3355 | 0.024 | 1.58144 / 40.75 | element 4 |
| 7 | -0.8984 | 0.815828 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.

# Reproduction lens, 6 elements, 35 mm, f/4

- lens: US5293270A/lens-table-1
- source: US5293270A
- example: Lens table 1, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4
- half_field_deg: 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 35 mm at f/4, with a half field of
19.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6 | 3.58 | 1.71615 / 53.6 | element 1 |
| 2 | 58.5 | 0.1 | air |  |
| 3 | 10.688 | 3.25 | 1.7762 / 49.6 | element 2 |
| 4 | 18.81 | 0.9 | 1.72311 / 29.5 | element 3 |
| 5 | 7.547 | 11.38 | air |  |
| 6 | -9.2 | 0.9 | 1.72311 / 29.5 | element 4 |
| 7 | -21.73 | 2.86 | 1.7762 / 49.6 | element 5 |
| 8 | -11.551 | 0.1 | air |  |
| 9 | 222.238 | 3.43 | 1.71615 / 53.8 | element 6 |
| 10 | -30.398 | 18.576712 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

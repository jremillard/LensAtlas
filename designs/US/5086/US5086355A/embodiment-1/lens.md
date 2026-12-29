# Wide-angle lens, 5 elements, 48.5 mm, f/5.6

- lens: US5086355A/embodiment-1
- source: US5086355A
- example: Table 1 (Embodiment 1), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.5
- f_number: 5.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 5 elements with spherical surfaces only. The focal length is 48.5 mm at f/5.6, with
a half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.02 | 3.93 | 1.78831 / 47.32 | element 1 |
| 2 | 24.66 | 1.08 | air |  |
| 3 | -44.1 | 1.3 | 1.584 / 31 | element 2 |
| 4 | 9.35 | 1.93 | air |  |
| 5 | 18.26 | 2.15 | 1.4914 / 57.8 | element 3 |
| 6 | -18.26 | 1.1 | air |  |
| 7 | infinity | 1.8 | air | stop |
| 8 | 5000 | 1.6 | 1.584 / 31 | element 4 |
| 9 | -24.13 | 1.5 | air |  |
| 10 | -18.96 | 1 | 1.72 / 52.14 | element 5 |
| 11 | 307.38 | 28.647896 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.5 | mm | 0.194 | printed | lens table of Table 1 (Embodiment 1) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

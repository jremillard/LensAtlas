# Camera lens, 5 elements, 6.84 mm, f/2.84

- lens: US5703726A/example-1
- source: US5703726A
- example: Example 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.84
- f_number: 2.84
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Reverse telephoto lens". It has 5 elements
with spherical surfaces only. The focal length is 6.84 mm at f/2.84, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.43 | 1.75 | 1.7725 / 49.6 | element 1 |
| 2 | 6.49 | 7.23 | air |  |
| 3 | -12.19 | 3.68 | 1.58215 / 42.1 | element 2 |
| 4 | -9.51 | 10.06 | air |  |
| 5 | infinity | 1.75 | air | stop |
| 6 | 6.42 | 2.6 | 1.7725 / 49.6 | element 3 |
| 7 | -10.05 | 0.6 | air |  |
| 8 | -5.89 | 1.5 | 1.72825 / 28.4 | element 4 |
| 9 | 5.89 | 0.7 | air |  |
| 10 | 30.92 | 1.86 | 1.65113 / 55.9 | element 5 |
| 11 | -6.56 | 1.05 | air |  |
| 12 | infinity | 3.56 | 1.5443 / 70.2 |  |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.76 | 1.53338 / 61.3 |  |
| 15 | infinity | 1.280378 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.84 | mm | 0.0274 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

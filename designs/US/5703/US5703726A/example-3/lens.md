# Camera lens, 5 elements, 6.83 mm, f/2.84

- lens: US5703726A/example-3
- source: US5703726A
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.83
- f_number: 2.84
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Reverse telephoto lens". It has 5 elements
with spherical surfaces only. The focal length is 6.83 mm at f/2.84, with a half field of 29.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -329.68 | 1.5 | 1.713 / 53.8 | element 1 |
| 2 | 9.26 | 10.9 | air |  |
| 3 | -116.45 | 3.68 | 1.713 / 53.8 | element 2 |
| 4 | -14 | 10.24 | air |  |
| 5 | infinity | 1.75 | air | stop |
| 6 | 5.03 | 2.6 | 1.6935 / 53.3 | element 3 |
| 7 | -4.23 | 1.52 | 1.78179 / 37.1 | element 4 |
| 8 | 4.23 | 0.6 | air |  |
| 9 | 16.98 | 1.86 | 1.5168 / 64.2 | element 5 |
| 10 | -6.36 | 1.03 | air |  |
| 11 | infinity | 3.56 | 1.5443 / 70.2 |  |
| 12 | infinity | 3 | air |  |
| 13 | infinity | 0.76 | 1.53338 / 61.3 |  |
| 14 | infinity | 1.315226 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.83 | mm | 0.0273 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

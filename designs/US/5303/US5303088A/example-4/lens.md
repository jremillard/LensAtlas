# Camera lens, 7 elements, 85.62 mm, f/4.5

- lens: US5303088A/example-4
- source: US5303088A
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.62
- f_number: 4.5
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
with spherical surfaces only. The focal length is 85.62 mm at f/4.5, with a half field of 29.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.943 | 4 | 1.51633 / 64.2 | element 1 |
| 2 | 48.486 | 25.31 | air |  |
| 3 | 93.697 | 7.04 | 1.69895 / 30.1 | element 2 |
| 4 | -287.518 | 0.2 | air |  |
| 5 | 172.051 | 2.6 | 1.62299 / 58.2 | element 3 |
| 6 | 31.858 | 33 | air |  |
| 7 | infinity | 23.1 | air | stop |
| 8 | 48.398 | 5 | 1.51633 / 64.2 | element 4 |
| 9 | 77.616 | 13.29 | air |  |
| 10 | -189.563 | 2.3 | 1.8061 / 41 | element 5 |
| 11 | 56.755 | 10.6 | 1.48749 / 70.2 | element 6 |
| 12 | -56.755 | 0.2 | air |  |
| 13 | 256.353 | 6.86 | 1.48749 / 70.2 | element 7 |
| 14 | -73.672 | 181.456771 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.62 | mm | 0.342 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

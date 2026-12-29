# Camera lens, 7 elements, 86.32 mm, f/4.2

- lens: US5303088A/example-1
- source: US5303088A
- example: Example 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.32
- f_number: 4.2
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus type lens". It has 7 elements
with spherical surfaces only. The focal length is 86.32 mm at f/4.2, with a half field of 29.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.704 | 4 | 1.51633 / 64.2 | element 1 |
| 2 | 49.5 | 22.47 | air |  |
| 3 | 93.927 | 7.95 | 1.69895 / 30.1 | element 2 |
| 4 | -326.91 | 0.2 | air |  |
| 5 | 153.193 | 2.6 | 1.62299 / 58.2 | element 3 |
| 6 | 32.26 | 33 | air |  |
| 7 | infinity | 24.56 | air | stop |
| 8 | 50.597 | 5 | 1.51633 / 64.2 | element 4 |
| 9 | 71.406 | 13.65 | air |  |
| 10 | -212.394 | 2.3 | 1.834 / 37.2 | element 5 |
| 11 | 62.858 | 10.4 | 1.51633 / 64.2 | element 6 |
| 12 | -62.858 | 0.2 | air |  |
| 13 | 319.849 | 7.2 | 1.51633 / 64.2 | element 7 |
| 14 | -71.648 | 181.278413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.32 | mm | 0.345 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

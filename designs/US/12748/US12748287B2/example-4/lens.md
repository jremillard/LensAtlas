# Wide-angle lens, 7 elements, 8.41 mm, f/2.88

- lens: US12748287B2/example-4
- source: US12748287B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.41
- f_number: 2.88
- half_field_deg: 50.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 7 elements with spherical surfaces only. The focal length is 8.41 mm at f/2.88,
with a half field of 50.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.523 | 0.9 | 1.53504 / 55.7 | element 1 |
| 2 | 27.071 | 2.16 | air |  |
| 3 | -9.038 | 0.9 | 1.53504 / 55.7 | element 2 |
| 4 | 20.238 | 1.89 | air |  |
| 5 | 4.85 | 1.74 | 1.5665 / 37.6 | element 3 |
| 6 | 11.149 | 2.82 | air |  |
| 7 | infinity | 1.09 | air |  |
| 8 | infinity | 1.34 | air |  |
| 9 | 11.402 | 2.87 | 1.53504 / 55.7 | element 4 |
| 10 | -14.044 | 1.28 | air |  |
| 11 | -3.237 | 0.9 | 1.6707 / 19.3 | element 5 |
| 12 | -6.923 | 0.25 | air |  |
| 13 | 38.368 | 2.84 | 1.53504 / 55.7 | element 6 |
| 14 | -6.796 | 0.3 | air |  |
| 15 | 3.419 | 1.5 | 1.53504 / 55.7 | element 7 |
| 16 | 3.263 | 5.5 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.41 | mm | 0.0336 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.16 | mm | 0.0286 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

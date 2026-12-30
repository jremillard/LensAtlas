# Wide-angle lens, 6 elements, 1.7 mm, f/2

- lens: US7580205B2/example-6
- source: US7580205B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.7
- f_number: 2
- half_field_deg: 84.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and imaging device". It has 6
elements with spherical surfaces only. The focal length is 1.7 mm at f/2, with a half field of 84.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 84.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.81 | 1.5 | 1.8348 / 42.7 | element 1 |
| 2 | 3.58 | 2.12 | air |  |
| 3 | infinity | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.8 | 0.96 | air |  |
| 5 | 17.14 | 2.69 | 1.7999 / 29.8 | element 3 |
| 6 | -6.37 | 1.55 | air |  |
| 7 | infinity | 0.34 | air | stop |
| 8 | -422.19 | 3 | 1.755 / 52.3 | element 4 |
| 9 | -5.2 | 0.24 | air |  |
| 10 | 7.12 | 2.89 | 1.713 / 53.9 | element 5 |
| 11 | -2.88 | 1.38 | 1.9229 / 18.9 | element 6 |
| 12 | -13.27 | 2.3 | air |  |
| 13 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

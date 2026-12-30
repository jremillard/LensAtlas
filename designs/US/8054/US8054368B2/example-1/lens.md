# Camera lens, 4 elements, 5.277 mm, f/2.8

- lens: US8054368B2/example-1
- source: US8054368B2
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.277
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging system, imaging apparatus, portable
terminal apparatus, onboard apparatus, and medical apparatus". It has 4 elements with spherical
surfaces only. The focal length is 5.277 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.07 | 1.11 | 1.47136 / 76.6 | element 1 |
| 2 | -15.959 | 0.8 | air |  |
| 3 | -2.162 | 0.679 | 1.60595 / 27 | element 2 |
| 4 | -9.117 | 0.1 | air |  |
| 5 | 6.048 | 1 | 1.51007 / 56.2 | element 3 |
| 6 | 29.492 | 0.314 | air |  |
| 7 | 2.16 | 1.1 | 1.51007 / 56.2 | element 4 |
| 8 | 1.782 | 0.7 | air |  |
| 9 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.277 | mm | 0.0211 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

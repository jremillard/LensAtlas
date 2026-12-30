# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US3958865A/table-1
- source: US3958865A
- example: Table I in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens system". It has
9 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.53019 | 0.12 | 1.60717 / 40.2 | element 1 |
| 2 | 3.407 | 0.01 | air |  |
| 3 | 0.55556 | 0.05 | 1.6935 / 53.4 | element 2 |
| 4 | 0.37037 | 0.18 | air |  |
| 5 | 1.35156 | 0.04 | 1.6935 / 53.4 | element 3 |
| 6 | 0.4929 | 0.16 | air |  |
| 7 | -3.33333 | 0.2 | 1.64769 / 33.9 | element 4 |
| 8 | -2 | 0.01 | air |  |
| 9 | 1.1921 | 0.24 | 1.72825 / 28.3 | element 5 |
| 10 | -4.52667 | 0.11 | air |  |
| 11 | -1.96067 | 0.05 | 1.76182 / 26.5 | element 6 |
| 12 | 0.66973 | 0.12 | 1.77252 / 49.6 | element 7 |
| 13 | 1.60718 | 0.06 | air |  |
| 14 | -1.92023 | 0.1 | 1.62041 / 60.3 | element 8 |
| 15 | -0.65381 | 0.01 | air |  |
| 16 | 8.31732 | 0.14 | 1.51633 / 64 | element 9 |
| 17 | -0.80733 | 1.56 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table I in text.md |
| bf | paraxial focus from the last surface |  | 1.56 | mm | 0.006 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the focal length 1.0 and a back focal distance of 1.56.
- The table was read by an AI from the text of the patent and traced before it was taken.

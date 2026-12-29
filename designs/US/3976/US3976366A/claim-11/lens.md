# Camera lens, 11 elements, 100 mm, f/3.5

- lens: US3976366A/claim-11
- source: US3976366A
- example: Claim 11, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus optical Co., Ltd. from the patent "Retrofocus-type ultra-wide angle
photographic lens system". It has 11 elements with spherical surfaces only. The focal length is 100
mm at f/3.5, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.76 | 21.74 | 1.804 / 46.57 | element 1 |
| 2 | 328.51 | 0.54 | air |  |
| 3 | 146.17 | 8.15 | 1.713 / 53.89 | element 2 |
| 4 | 60.03 | 40.06 | air |  |
| 5 | 109.36 | 8.15 | 1.713 / 53.89 | element 3 |
| 6 | 56.62 | 8.23 | air |  |
| 7 | 116.18 | 5.43 | 1.713 / 53.89 | element 4 |
| 8 | 56.14 | 6.8 | air |  |
| 9 | 160.99 | 21.24 | 1.59551 / 39.21 | element 5 |
| 10 | -407.21 | 0.82 | air |  |
| 11 | 230.55 | 5.43 | 1.804 / 46.57 | element 6 |
| 12 | 62.57 | 42.45 | 1.61659 / 36.63 | element 7 |
| 13 | -71.94 | 8.7 | air |  |
| 14 | -130.41 | 37.34 | 1.80518 / 25.43 | element 8 |
| 15 | 323.41 | 3.26 | air |  |
| 16 | -270.88 | 12.5 | 1.48606 / 81.49 | element 9 |
| 17 | -73.41 | 0.82 | air |  |
| 18 | -292.45 | 14.13 | 1.48606 / 81.49 | element 10 |
| 19 | -108.62 | 0.82 | air |  |
| 20 | -254.89 | 15.49 | 1.48606 / 81.49 | element 11 |
| 21 | -110.77 | 202.241889 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Claim 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 202.23 | mm | 0.809 | printed | lens table of Claim 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives F/3.5 and a full angle of about 100 degrees for the lenses of this
  invention, not for this table alone.

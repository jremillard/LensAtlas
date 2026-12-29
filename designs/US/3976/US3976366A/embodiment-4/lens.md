# Camera lens, 11 elements, 100 mm, f/3.5

- lens: US3976366A/embodiment-4
- source: US3976366A
- example: Embodiment 4, in text.md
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
| 1 | 345.61 | 17.48 | 1.6935 / 53.34 | element 1 |
| 2 | 381 | 0.55 | air |  |
| 3 | 202.12 | 20.76 | 1.64 / 60.25 | element 2 |
| 4 | 372.24 | 0.55 | air |  |
| 5 | 112.77 | 8.2 | 1.804 / 46.57 | element 3 |
| 6 | 51.04 | 21.66 | air |  |
| 7 | 94.28 | 8.2 | 1.804 / 46.57 | element 4 |
| 8 | 60.69 | 11.11 | air |  |
| 9 | 81.57 | 5.46 | 1.804 / 46.57 | element 5 |
| 10 | 54.67 | 8.2 | air |  |
| 11 | 115.82 | 5.46 | 1.804 / 46.57 | element 6 |
| 12 | 50.12 | 61.12 | 1.5927 / 35.54 | element 7 |
| 13 | -74.21 | 8.74 | air |  |
| 14 | -202.01 | 37.76 | 1.804 / 46.57 | element 8 |
| 15 | -92.86 | 5.46 | 1.80518 / 25.43 | element 9 |
| 16 | 400.39 | 3.28 | air |  |
| 17 | -232.64 | 14.59 | 1.618 / 63.38 | element 10 |
| 18 | -75.14 | 0.82 | air |  |
| 19 | -705.46 | 15.57 | 1.618 / 63.38 | element 11 |
| 20 | -133.68 | 202.144703 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 202.16 | mm | 0.809 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives F/3.5 and a full angle of about 100 degrees for the lenses of this
  invention, not for this table alone.

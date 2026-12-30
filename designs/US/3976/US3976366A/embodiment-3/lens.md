# Wide-angle lens, 11 elements, 100 mm, f/3.5

- lens: US3976366A/embodiment-3
- source: US3976366A
- example: Embodiment 3, in text.md
- type: wide-angle lens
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

A wide-angle lens by Olympus optical Co., Ltd. from the patent "Retrofocus-type ultra-wide angle
photographic lens system". It has 11 elements with spherical surfaces only. The focal length is 100
mm at f/3.5, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.62 | 21.86 | 1.6935 / 50.81 | element 1 |
| 2 | 417.07 | 0.55 | air |  |
| 3 | 125.42 | 8.2 | 1.64 / 60.25 | element 2 |
| 4 | 62.58 | 22.79 | air |  |
| 5 | 104.56 | 8.2 | 1.67 / 57.33 | element 3 |
| 6 | 64.1 | 11.38 | air |  |
| 7 | 100.38 | 8.2 | 1.713 / 53.89 | element 4 |
| 8 | 67.32 | 9.95 | air |  |
| 9 | 101.93 | 5.47 | 1.713 / 53.89 | element 5 |
| 10 | 69.36 | 9.57 | air |  |
| 11 | 159.73 | 23.39 | 1.69895 / 30.12 | element 6 |
| 12 | -348.08 | 0.82 | air |  |
| 13 | 426.77 | 5.47 | 1.804 / 46.57 | element 7 |
| 14 | 47.22 | 45.11 | 1.62374 / 47.1 | element 8 |
| 15 | -72.21 | 8.75 | air |  |
| 16 | -111.52 | 44.94 | 1.84666 / 23.88 | element 9 |
| 17 | 464.87 | 3.28 | air |  |
| 18 | -278.28 | 14.59 | 1.618 / 63.38 | element 10 |
| 19 | -80.52 | 0.82 | air |  |
| 20 | -533.62 | 15.58 | 1.618 / 63.38 | element 11 |
| 21 | -110.31 | 202.156264 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 202.175 | mm | 0.809 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
- Misprint corrected: the radius of surface 20 is printed as 533.62 and taken as -533.62. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

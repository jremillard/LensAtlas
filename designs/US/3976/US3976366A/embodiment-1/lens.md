# Wide-angle lens, 11 elements, 100 mm, f/3.5

- lens: US3976366A/embodiment-1
- source: US3976366A
- example: Embodiment 1, in text.md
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
| 1 | 190.75 | 24.59 | 1.6779 / 55.33 | element 1 |
| 2 | 338.6 | 0.55 | air |  |
| 3 | 116.61 | 8.2 | 1.7859 / 44.24 | element 2 |
| 4 | 58.66 | 35.08 | air |  |
| 5 | 109.84 | 8.2 | 1.7859 / 44.24 | element 3 |
| 6 | 58.41 | 10.93 | air |  |
| 7 | 107.9 | 5.46 | 1.7859 / 44.24 | element 4 |
| 8 | 61.18 | 10.93 | air |  |
| 9 | 203.49 | 20.55 | 1.59551 / 39.21 | element 5 |
| 10 | -390.66 | 0.82 | air |  |
| 11 | 204.5 | 5.46 | 1.6968 / 55.62 | element 6 |
| 12 | 48.75 | 39.12 | 1.5927 / 35.54 | element 7 |
| 13 | -73.14 | 8.74 | air |  |
| 14 | -131.43 | 39.34 | 1.8074 / 35.43 | element 8 |
| 15 | -70.21 | 5.46 | 1.84666 / 23.88 | element 9 |
| 16 | 326.17 | 4.37 | air |  |
| 17 | -364.77 | 14.59 | 1.618 / 63.38 | element 10 |
| 18 | -78.24 | 0.82 | air |  |
| 19 | -485.85 | 15.57 | 1.618 / 63.38 | element 11 |
| 20 | -116.31 | 203.282878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 203.33 | mm | 0.813 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
- Misprint corrected: the radius of surface 3 is printed as 166.61 and taken as 116.61. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.

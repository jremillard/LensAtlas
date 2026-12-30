# Wide-angle lens, 9 elements, 100 mm, f/3.5

- lens: US3976366A/embodiment-2
- source: US3976366A
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 9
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
photographic lens system". It has 9 elements with spherical surfaces only. The focal length is 100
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
| 1 | 402.74 | 21.86 | 1.72 / 42.08 | element 1 |
| 2 | 897.45 | 0.55 | air |  |
| 3 | 170.35 | 8.2 | 1.618 / 63.38 | element 2 |
| 4 | 74.51 | 27.32 | air |  |
| 5 | 132.12 | 6.56 | 1.713 / 53.98 | element 3 |
| 6 | 71.9 | 16.39 | air |  |
| 7 | 120.35 | 5.46 | 1.713 / 53.98 | element 4 |
| 8 | 62.65 | 13.66 | air |  |
| 9 | 218.55 | 30 | 1.5927 / 35.54 | element 5 |
| 10 | -278.53 | 0.82 | air |  |
| 11 | 436.34 | 56.01 | 1.5927 / 35.54 | element 6 |
| 12 | -99.36 | 8.74 | air |  |
| 13 | -105.49 | 40.77 | 1.80518 / 25.43 | element 7 |
| 14 | 242.14 | 2.73 | air |  |
| 15 | 1535.19 | 9.13 | 1.618 / 63.38 | element 8 |
| 16 | -95.99 | 0.82 | air |  |
| 17 | -852.91 | 15.57 | 1.64 / 60.25 | element 9 |
| 18 | -108.58 | 202.192412 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 202.18 | mm | 0.809 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
- Misprint corrected: the radius of surface 17 is printed as 852.91 and taken as -852.91. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

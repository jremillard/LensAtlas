# Camera lens, 7 elements, 1 mm, f/1.2

- lens: US3938884A/embodiment-1
- source: US3938884A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture photographic lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/1.2, with a
half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8731 | 0.1034 | 1.8061 / 40.9 | element 1 |
| 2 | 3.5977 | 0.0023 | air |  |
| 3 | 0.458 | 0.0982 | 1.8061 / 40.9 | element 2 |
| 4 | 0.721 | 0.0454 | air |  |
| 5 | 0.8444 | 0.0268 | 1.7847 / 26.2 | element 3 |
| 6 | 0.3054 | 0.32 | air |  |
| 7 | -0.351 | 0.0268 | 1.78472 / 25.7 | element 4 |
| 8 | 3.2095 | 0.1327 | 1.79952 / 42.2 | element 5 |
| 9 | -0.6036 | 0.0018 | air |  |
| 10 | -2.3687 | 0.1107 | 1.79952 / 42.2 | element 6 |
| 11 | -0.6074 | 0.0023 | air |  |
| 12 | 1.9981 | 0.0504 | 1.7859 / 44.2 | element 7 |
| 13 | -5.2395 | 0.706254 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.7066 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- Misprint corrected: the thickness of surface 1 is printed as 1.034 and taken as 0.1034. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

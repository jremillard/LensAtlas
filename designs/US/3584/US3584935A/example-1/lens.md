# Camera lens, 15 elements, 35.992 mm, f/2.8

- lens: US3584935A/example-1
- source: US3584935A
- example: Example 1 (the only one), page 9 of the PDF
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.992
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "IMPROVED WIDE ANGLE ZOOM
OBJECTIVE LENS SYSTEM". It has 15 elements with spherical surfaces only. The focal length is 35.992
mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 17. The lens table prints only the whole space. The Zemax file has the
  stop 1.194 behind surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 266 | 2.8 | 1.80518 / 25.5 | element 1 |
| 2 | 104.5 | 7.4 | 1.64 / 60.2 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 64.25 | 6.5 | 1.62041 / 60.3 | element 3 |
| 5 | 191.282 | 2.246 | air |  |
| 6 | 501.01 | 3.7 | 1.80518 / 25.5 | element 4 |
| 7 | -144.785 | 1.5 | 1.67003 / 47.2 | element 5 |
| 8 | 26.326 | 6.8 | air |  |
| 9 | 470.07 | 1.5 | 1.62041 / 60.3 | element 6 |
| 10 | 46.61 | 5.5 | air |  |
| 11 | 39.703 | 3 | 1.80518 / 25.5 | element 7 |
| 12 | 69.777 | 45.122 | air |  |
| 13 | 70 | 3 | 1.62041 / 60.3 | element 8 |
| 14 | -86.56 | 0.1 | air |  |
| 15 | 41.61 | 5 | 1.64 / 60.2 | element 9 |
| 16 | -54 | 0.9 | 1.80518 / 25.5 | element 10 |
| 17 | 876.482 | 4.194 | air |  |
| 18 | -64.08 | 1 | 1.6968 / 55.6 | element 11 |
| 19 | 24.08 | 5.8 | 1.71736 / 29.5 | element 12 |
| 20 | 38.585 | 5 | air |  |
| 21 | -122.5 | 5 | 1.8061 / 41 | element 13 |
| 22 | -38.25 | 4.2 | air |  |
| 23 | infinity | 8 | 1.755 / 52.4 | element 14 |
| 24 | -23.77 | 1.5 | 1.7552 / 27.5 | element 15 |
| 25 | -83.107 | 48.4828 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.992 | mm | 0.144 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 9 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003584935_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- The other two positions: f 50.991 with d5 = 16.246, d12 = 28.854, d17 = 6.462, and f 100 with
  42.246, 0.903 and 8.413.

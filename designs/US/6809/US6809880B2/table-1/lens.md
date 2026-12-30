# Zoom lens, 10 elements, 29 mm, f/3.7

- lens: US6809880B2/table-1
- source: US6809880B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 3.7
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29 mm at f/3.7, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.655 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.545 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 22.369 | 7.93 | air |  |
| 3 | 777.868 | 1.3 | 1.58913 / 61.2 | element 2 |
| 4 | 34.106 | 0.7 | air |  |
| 5 | 28.951 | 3.45 | 1.84666 / 23.8 | element 3 |
| 6 | 44.321 | 35.76 | air |  |
| 7 | 25.401 | 3.78 | 1.58913 / 61.2 | element 4 |
| 8 | -57.053 | 0.1 | air |  |
| 9 | 32.554 | 4.26 | 1.5569 / 48.6 | element 5 |
| 10 | -26.669 | 2.2 | 1.80518 / 25.4 | element 6 |
| 11 | 164.411 | 4.15 | air |  |
| 12 | -48.22 | 2.5 | 1.80518 / 25.4 | element 7 |
| 13 | -15 | 1.1 | 1.72 / 43.7 | element 8 |
| 14 | 43.891 | 9.15 | air |  |
| 15 | -264.346 | 3.35 | 1.7725 / 49.6 | element 9 |
| 16 | -19.417 | 0.9 | air |  |
| 17 | -14.553 | 1.2 | 1.80518 / 25.4 | element 10 |
| 18 | -23.594 | 36.677923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.69 | mm | 0.147 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- Misprint corrected: the radius of surface 17 is printed as 14.553 and taken as -14.553. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

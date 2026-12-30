# Telephoto lens, 8 elements, 291.01 mm, f/4.1

- lens: US7715116B2/table-1
- source: US7715116B2
- example: Table 1, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.01
- f_number: 4.1
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Hoya Corporation from the patent "Telephoto lens system". It has 8 elements with
spherical surfaces only. The focal length is 291.01 mm at f/4.1, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 7.28 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.225 | 8.31 | 1.48749 / 70.2 | element 1 |
| 2 | -1623.208 | 0.5 | air |  |
| 3 | 74.138 | 12 | 1.43875 / 95 | element 2 |
| 4 | 2644.674 | 2.71 | air |  |
| 5 | infinity | 3.5 | 1.80651 / 43.2 | element 3 |
| 6 | 220.986 | 42.49 | air |  |
| 7 | 56.983 | 2.5 | 1.74851 / 43.8 | element 4 |
| 8 | 31.982 | 9.24 | 1.497 / 81.6 | element 5 |
| 9 | 515.563 | 11.28 | air |  |
| 10 | -428.107 | 5.98 | 1.82952 / 24.4 | element 6 |
| 11 | -75.095 | 2.57 | 1.578 / 47.8 | element 7 |
| 12 | 35.98 | 74.74 | air |  |
| 13 | -80.226 | 5.39 | 1.62586 / 35.8 | element 8 |
| 14 | -55.206 | 53.918978 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.01 | mm | 1.16 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54 | mm | 0.216 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 9, 12 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

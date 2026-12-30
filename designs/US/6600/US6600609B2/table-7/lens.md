# Telephoto lens, 9 elements, 1 mm, f/3.2

- lens: US6600609B2/table-7
- source: US6600609B2
- example: Table 7 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.2
- half_field_deg: 13.1
- wavelength_um: 0.5461
- reading: AI

## Description

A telephoto lens by Fuji Photo Film Optical Co., Ltd. from the patent "Inner-focus-type lens". It
has 9 elements with spherical surfaces only. The focal length is 1 mm at f/3.2, with a half field of
13.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.51139 | 0.06001 | 1.78287 / 50.1 | element 1 |
| 2 | 2.40931 | 0.00667 | air |  |
| 3 | 0.23958 | 0.09334 | 1.49845 / 81.6 | element 2 |
| 4 | 0.75431 | 0.02333 | 1.66922 / 32.5 | element 3 |
| 5 | 0.18166 | 0.04 | air |  |
| 6 | 0.30732 | 0.04 | 1.49845 / 81.6 | element 4 |
| 7 | 0.69148 | 0.03334 | air |  |
| 8 | 5.43649 | 0.012 | 1.72233 / 50.8 | element 5 |
| 9 | 0.11616 | 0.04 | 1.75345 / 38.3 | element 6 |
| 10 | 0.28341 | 0.17712 | air |  |
| 11 | 0.91775 | 0.06667 | 1.56433 / 45.3 | element 7 |
| 12 | -0.34185 | 0.01253 | air |  |
| 13 | -0.19603 | 0.03334 | 1.80263 / 32.5 | element 8 |
| 14 | -1.37203 | 0.08001 | 1.80811 / 46.6 | element 9 |
| 15 | -0.25291 | 0.4627136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 in text.md |
| f1 | focal length | surfaces 1 to 7 | 0.705 | mm | 0.002 | printed | Table 7 in text.md |
| f2 | focal length | surfaces 8 to 10 | -0.448 | mm | 0.002 | printed | Table 7 in text.md |
| f3 | focal length | surfaces 11 to 15 | 0.588 | mm | 0.002 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands between surface 10 and surface 11. Its place is not printed.
- The lengths are for a focal length of 1. The patent names 200 mm for film of 6 x 8 cm.
- The lens focuses with the group of surfaces 8 to 10. The patent draws aberrations for an object at
  8.5 times the focal length, but does not print the spaces for it.
- The table was read by an AI from the text of the patent and traced before it was taken.

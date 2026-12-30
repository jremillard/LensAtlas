# Zoom lens, 11 elements, 29.003 mm

- lens: US5724192A/embodiment-3
- source: US5724192A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.003
- f_number: not given
- half_field_deg: 36.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 29.003 mm, with a half field of 36.87
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.87 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.696 | 1.8 | 1.80518 / 25.46 | element 1 |
| 2 | -42.929 | 0.1 | air |  |
| 3 | -196.461 | 2.22 | 1.63854 / 55.45 | element 2 |
| 4 | -30.051 | 2.4 | air |  |
| 5 | -18.799 | 0.85 | 1.834 / 37.34 | element 3 |
| 6 | 8.349 | 4.55 | 1.72825 / 28.32 | element 4 |
| 7 | -44.166 | 0.1 | air |  |
| 8 | 20.127 | 5.39 | 1.51823 / 58.96 | element 5 |
| 9 | -9.729 | 6 | 1.834 / 37.34 | element 6 |
| 10 | -14.594 | 0.1 | air |  |
| 11 | 43.443 | 2.5 | 1.5168 / 64.2 | element 7 |
| 12 | -13.099 | 0.8 | 1.84666 / 23.78 | element 8 |
| 13 | -29.593 | 1.2 | air |  |
| 14 | infinity | 7.85 | air | stop |
| 15 | 94.437 | 2.94 | 1.72825 / 28.32 | element 9 |
| 16 | -16.503 | 0.1 | air |  |
| 17 | -22.748 | 1 | 1.7725 / 49.62 | element 10 |
| 18 | 32.976 | 4.36 | air |  |
| 19 | -9.169 | 1.2 | 1.757 / 47.71 | element 11 |
| 20 | -37.885 | 8.497303 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.003 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.499 | mm | 0.034 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Misprint corrected: the radius of surface 3 is printed as 196.461 and taken as -196.461. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

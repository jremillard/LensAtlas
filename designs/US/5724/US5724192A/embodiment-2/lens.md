# Zoom lens, 11 elements, 28.998 mm

- lens: US5724192A/embodiment-2
- source: US5724192A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.998
- f_number: not given
- half_field_deg: 36.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 28.998 mm, with a half field of 36.72
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.72 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.22 | 1.15 | 1.84666 / 23.78 | element 1 |
| 2 | -63.28 | 0.1 | air |  |
| 3 | 173.961 | 3.4 | 1.58913 / 61.25 | element 2 |
| 4 | -26.734 | 2.89 | air |  |
| 5 | -15.939 | 0.85 | 1.8042 / 46.5 | element 3 |
| 6 | 9.301 | 3.08 | 1.72825 / 28.32 | element 4 |
| 7 | -56.868 | 0.37 | air |  |
| 8 | 21.385 | 3.86 | 1.51823 / 58.96 | element 5 |
| 9 | -7.731 | 6.1 | 1.7859 / 43.93 | element 6 |
| 10 | -12.206 | 0.1 | air |  |
| 11 | 32.85 | 2.8 | 1.5168 / 64.2 | element 7 |
| 12 | -11.482 | 0.8 | 1.84666 / 23.78 | element 8 |
| 13 | -34.5 | 1.2 | air |  |
| 14 | infinity | 9.07 | air | stop |
| 15 | -82.495 | 2.9 | 1.80518 / 25.46 | element 9 |
| 16 | -16.65 | 0.1 | air |  |
| 17 | -22.913 | 1 | 1.62299 / 58.12 | element 10 |
| 18 | 62.21 | 3.89 | air |  |
| 19 | -10.996 | 1.2 | 1.757 / 47.71 | element 11 |
| 20 | -89.15 | 8.48279 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.998 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.491 | mm | 0.034 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- Misprint corrected: the radius of surface 1 is printed as -26.22 and taken as -29.22. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.

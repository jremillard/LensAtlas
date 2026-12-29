# Telephoto lens, 8 elements, 1 mm, f/4

- lens: US6445511B1/embodiment-2
- source: US6445511B1
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., Ltd. from the patent "Inner-focus-type lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/4, with a half field of 9.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4457 | 0.06373 | 1.497 / 81.6 | element 1 |
| 2 | -3.8818 | 0.0041 | air |  |
| 3 | 0.2791 | 0.04598 | 1.618 / 63.4 | element 2 |
| 4 | -1.688 | 0.01676 | 1.65412 / 39.7 | element 3 |
| 5 | 0.365 | 0.00354 | air |  |
| 6 | 0.1756 | 0.01742 | 1.72342 / 38 | element 4 |
| 7 | 0.1476 | 0.0479 | air |  |
| 8 | 0.4521 | 0.02395 | 1.6727 / 32.1 | element 5 |
| 9 | -1.0754 | 0.01437 | 1.83481 / 42.7 | element 6 |
| 10 | 0.3345 | 0.13012 | air |  |
| 11 | infinity | 0.04208 | air | stop |
| 12 | -0.2921 | 0.01197 | 1.6134 / 44.3 | element 7 |
| 13 | 0.443 | 0.0187 | air |  |
| 14 | 0.7211 | 0.05253 | 1.713 / 53.9 | element 8 |
| 15 | -0.2671 | 0.52566 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces are those for an object at infinity. For an object at 8.5 m the patent prints 0.14326
  and 0.03476 mm behind surfaces 7 and 10.

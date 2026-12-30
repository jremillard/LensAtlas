# Zoom lens, 8 elements, 235.3 mm, f/11

- lens: US4331388A/embodiment-2
- source: US4331388A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 235.3
- f_number: 11
- half_field_deg: 20
- magnification: -1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Xerox Corporation from the patent "Gas zoom lens". It has 8 elements with spherical
surfaces only. The focal length is 235.3 mm at f/11, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 379.18 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.328 | 8.4 | 1.651 / 55.8 | element 1 |
| 2 | 78.6647 | 31.8409 | air |  |
| 3 | 68.7752 | 11.28 | 1.651 / 55.8 | element 2 |
| 4 | -147.852 | 7.2 | 1.526 / 51 | element 3 |
| 5 | 385.7787 | 0.5 | air |  |
| 6 | 35.0314 | 6.48 | 1.633 / 57.7 | element 4 |
| 7 | 30.6058 | 25.941 | air |  |
| 8 | -70.4804 | 6.48 | 1.746 / 27.9 | element 5 |
| 9 | 1518.4936 | 4.4984 | air |  |
| 10 | -4192.0727 | 7.2 | 1.591 / 39.7 | element 6 |
| 11 | -25.5272 | 11.68 | 1.645 / 37 | element 7 |
| 12 | -67.6515 | 0.5 | air |  |
| 13 | -2415.7485 | 8.4 | 1.651 / 55.8 | element 8 |
| 14 | -294.0486 | 450.261 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 235.3 | mm | 0.941 | printed | lens table of Embodiment 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.008 | printed | table 4 in text.md |
| bf | paraxial image, object at the given distance |  | 451.18 | mm | 1.9 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between surfaces 7 and 8 is filled with a gas. The table with index 1.000 for it is the
  state for magnification 1; with a gas index of 1.003 and 1.007 the focal length is 231.6 and
  224.6, the magnification 0.78 and 0.647, the object distance 437.72 and 481.98 and the image
  distance 392.65 and 348.38, at F/12.4 and F/13.4.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
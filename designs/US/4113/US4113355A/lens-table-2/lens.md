# Zoom lens, 15 elements, 8.500001 to 40.50219 mm, f/1.8

- lens: US4113355A/lens-table-2
- source: US4113355A
- example: Lens table 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.500001 to 40.50219
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Macro zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 8.500001 to 40.50219 mm at f/1.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d26 |
|---|---|---|---|---|---|---|
| 1 | 8.5000008 | 1.8 | 0.8827 | 7.0833 | 12.403 | 11.11289 |
| 2 | 15.989001 | 1.8 | 7.2859 | 2.0313 | 11.0524 | 11.11265 |
| 3 | 40.502194 | 1.8 | 12.6563 | 5.1116 | 2.6017 | 11.11261 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.27 | 1.5 | 1.80518 / 25.2 | element 1 |
| 2 | 26.71 | 9 | 1.6779 / 55.3 | element 2 |
| 3 | -132.8 | 0.1 | air |  |
| 4 | 24 | 5.5 | 1.67 / 57.4 | element 3 |
| 5 | 88.80826 | d5 | air |  |
| 6 | 1089 | 0.9 | 1.6935 / 53.3 | element 4 |
| 7 | 11.08 | 2.9 | air |  |
| 8 | -37.68 | 0.9 | 1.6935 / 53.3 | element 5 |
| 9 | 17.22 | 2.3 | 1.80518 / 25.4 | element 6 |
| 10 | 139.25799 | d10 | air |  |
| 11 | -15.74 | 2 | 1.65844 / 50.9 | element 7 |
| 12 | 17.02 | 2 | 1.80518 / 25.2 | element 8 |
| 13 | 119.77414 | d13 | air |  |
| 14 | 34.95 | 3.5 | 1.66672 / 48.3 | element 9 |
| 15 | -12.18 | 0.8 | 1.7552 / 27.5 | element 10 |
| 16 | -34.65409 | 9 | air |  |
| 17 | 26.57 | 2.9 | 1.66672 / 48.3 | element 11 |
| 18 | 376.2 | 1.5 | air |  |
| 19 | 17.98 | 2.6 | 1.66672 / 48.3 | element 12 |
| 20 | 67.78 | 3 | air |  |
| 21 | -21.42 | 3 | 1.80518 / 25.4 | element 13 |
| 22 | 16.76 | 2 | air |  |
| 23 | 79.31 | 3 | 1.62299 / 58.2 | element 14 |
| 24 | -14.12 | 0.1 | air |  |
| 25 | 12.96 | 2.6 | 1.62299 / 58.2 | element 15 |
| 26 | 44.08348 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5000008 | mm | 0.034 | printed | Lens table 2 in text.md |
| f_2 | focal length | position 2 | 15.989001 | mm | 0.064 | printed | Lens table 2 in text.md |
| f_3 | focal length | position 3 | 40.502194 | mm | 0.162 | printed | Lens table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Three misprints were corrected. Surface 3 is printed 132.8 and surface 8 is printed 37.68, both
  without a minus sign, and thickness 6 is printed 9 instead of 0.9. Corrected, the groups have the
  printed focal lengths to all digits (31.4078, -12.00000, -24.94920, 30.39297 and 19.65985), all
  three focal lengths of the lens follow and the image stays in one place.
- The table of spaces prints 8.000008 for the shortest focal length, the heading 8.5000008. The lens
  gives 8.5001.
- The fourth space, 9.0000 at all positions, is thickness 16.
- The table was read by an AI from the text of the patent and traced before it was taken.

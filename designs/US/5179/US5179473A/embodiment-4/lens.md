# Zoom lens, 9 elements, 55.65 mm, f/3.13

- lens: US5179473A/embodiment-4
- source: US5179473A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.65
- f_number: 3.13
- half_field_deg: 17.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 55.65 mm at f/3.13, with a half field of 17.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.72 | 5.27 | 1.51825 / 64.1 | element 1 |
| 2 | 484.537 | 0.2 | air |  |
| 3 | 62.211 | 2 | 1.71615 / 53.8 | element 2 |
| 4 | 30.785 | 13.45 | air |  |
| 5 | -79.625 | 2 | 1.79012 / 44.2 | element 3 |
| 6 | 128.038 | 0.2 | air |  |
| 7 | 62.813 | 9 | 1.70443 / 30.1 | element 4 |
| 8 | -256.127 | 89.93 | air |  |
| 9 | 160.172 | 7.78 | 1.69979 / 55.5 | element 5 |
| 10 | -91.804 | 2.1 | air |  |
| 11 | -60.358 | 3 | 1.51825 / 64.1 | element 6 |
| 12 | -180.722 | 32.28 | air |  |
| 13 | -66.011 | 4 | 1.79191 / 25.7 | element 7 |
| 14 | 349.936 | 2.49 | air |  |
| 15 | -193.41 | 5.68 | 1.71615 / 53.8 | element 8 |
| 16 | -60.54 | 0.2 | air |  |
| 17 | 213.314 | 7.51 | 1.71615 / 53.8 | element 9 |
| 18 | -89.905 | 122.488148 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55.65 | mm | 0.223 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

# Zoom lens, 10 elements, 1.92 mm

- lens: US5877901A/embodiment-4
- source: US5877901A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Super wide-angle zoom lens". It
has 10 elements with spherical surfaces only. The focal length is 1.92 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.123 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 8.995 | 10.35 | air |  |
| 3 | -12.239 | 1.93 | 1.804 / 46.6 | element 2 |
| 4 | 9.073 | 7.06 | 1.74077 / 27.8 | element 3 |
| 5 | -22.851 | 18.97 | air |  |
| 6 | -34.24 | 7.6 | 1.70154 / 41.2 | element 4 |
| 7 | -9.969 | 1.21 | 1.84666 / 23.8 | element 5 |
| 8 | -17.364 | 0.1 | air |  |
| 9 | 21.921 | 2.51 | 1.7725 / 49.6 | element 6 |
| 10 | -374.823 | 1.9 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 12 | infinity | 1.9 | air |  |
| 13 | -15.278 | 2.7 | 1.84666 / 23.8 | element 7 |
| 14 | 10.546 | 3.8 | 1.64769 / 33.8 | element 8 |
| 15 | -47.414 | 0.1 | air |  |
| 16 | 24.119 | 4.72 | 1.6968 / 55.5 | element 9 |
| 17 | -18.574 | 0.1 | air |  |
| 18 | 10.045 | 3.01 | 1.7725 / 49.6 | element 10 |
| 19 | 19.703 | 5.36 | air |  |
| 20 | infinity | 3.5 | 1.49782 / 66.8 |  |
| 21 | infinity | 0.001465 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 10 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

# Telephoto lens, 11 elements, 30.9 mm

- lens: US5082360A/embodiment-5
- source: US5082360A
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.9
- f_number: not given
- half_field_deg: 2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Compound zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 30.9 mm, with a half field of 2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 2.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.763 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.223 | 2.8 | air |  |
| 3 | 17.804 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -117.96 | 2.5 | air |  |
| 5 | -20.603 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -26.173 | 1.3 | air |  |
| 7 | 52.645 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 9.276 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -69.394 | 1.2 | air |  |
| 10 | 51.684 | 4.6 | 1.48749 / 70.4 | element 6 |
| 11 | -10.366 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.798 | 2.01 | air |  |
| 13 | -35.887 | 1.2 | 1.5186 / 70 | element 8 |
| 14 | -25.338 | 10.19 | air |  |
| 15 | -40.025 | 2.5 | 1.79631 / 40.9 | element 9 |
| 16 | -15.07 | 1.8 | air |  |
| 17 | -12.815 | 1.1 | 1.713 / 53.9 | element 10 |
| 18 | -138.923 | 3.2 | air |  |
| 19 | -13.816 | 2.1 | 1.713 / 54 | element 11 |
| 20 | -49.714 | 9.51458 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9 | mm | 0.124 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.5124 | mm | 0.038 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

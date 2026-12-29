# Zoom lens, 7 elements, 67.38 mm, f/4.04

- lens: US5179473A/embodiment-1
- source: US5179473A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.38
- f_number: 4.04
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 67.38 mm at f/4.04, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.879 | 2.4 | 1.71615 / 53.8 | element 1 |
| 2 | 29.878 | 11.04 | air |  |
| 3 | -79.012 | 2 | 1.72341 / 50.3 | element 2 |
| 4 | 98.533 | 0.5 | air |  |
| 5 | 57.102 | 3.99 | 1.70443 / 30.1 | element 3 |
| 6 | -222.256 | 51.38 | air |  |
| 7 | 68.177 | 5.6 | 1.69979 / 55.5 | element 4 |
| 8 | 544.458 | 27.1 | air |  |
| 9 | -38.566 | 4.5 | 1.76859 / 26.5 | element 5 |
| 10 | 260.4 | 1.33 | air |  |
| 11 | -348.41 | 6.66 | 1.72341 / 50.3 | element 6 |
| 12 | -47.202 | 0.15 | air |  |
| 13 | 249.344 | 8.26 | 1.71615 / 53.8 | element 7 |
| 14 | -78.072 | 123.034834 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.38 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

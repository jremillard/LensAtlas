# Zoom lens, 7 elements, 65.02 mm, f/4.05

- lens: US5179473A/embodiment-5
- source: US5179473A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.02
- f_number: 4.05
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 65.02 mm at f/4.05, with a half field of 15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.514 | 2.4 | 1.71615 / 53.8 | element 1 |
| 2 | 30.056 | 10.5 | air |  |
| 3 | -76.715 | 2 | 1.72341 / 50.3 | element 2 |
| 4 | 88.606 | 0.5 | air |  |
| 5 | 56.527 | 4.47 | 1.70443 / 30.1 | element 3 |
| 6 | -206.284 | 61.7 | air |  |
| 7 | 65.024 | 6.8 | 1.69979 / 55.5 | element 4 |
| 8 | -608.465 | 3.78 | air |  |
| 9 | -45.59 | 16.51 | 1.76859 / 26.5 | element 5 |
| 10 | 190.642 | 1.64 | air |  |
| 11 | -249.375 | 6.72 | 1.72341 / 50.3 | element 6 |
| 12 | -51.727 | 0.15 | air |  |
| 13 | -5091.715 | 3.57 | 1.71615 / 53.8 | element 7 |
| 14 | -79.922 | 130.059129 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.02 | mm | 0.26 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.

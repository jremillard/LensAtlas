# Eyepiece, 9 elements, 27.8 mm

- lens: US11054609B2/example-2
- source: US11054609B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.8
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by NIKON VISION CO., LTD. from the patent "Binoculars and ocular lens". It has 9
elements with spherical surfaces only. The focal length is 27.8 mm, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4 | 13 | 1.7725 / 49.6 | element 1 |
| 2 | 75 | 3 | 1.72 / 43.7 | element 2 |
| 3 | 16.5 | 8.4 | air |  |
| 4 | -31 | 2.5 | 1.5168 / 63.9 | element 3 |
| 5 | -79.2 | 20.3 | air |  |
| 6 | -28.5 | 2.2 | 1.8052 / 25.4 | element 4 |
| 7 | -102 | 10.2 | 1.7725 / 49.6 | element 5 |
| 8 | -30 | 0.5 | air |  |
| 9 | 206.5 | 6.8 | 1.7725 / 49.6 | element 6 |
| 10 | -102 | 0.5 | air |  |
| 11 | 61.5 | 9 | 1.7725 / 49.6 | element 7 |
| 12 | -206.5 | 0.5 | air |  |
| 13 | 31 | 12.2 | 1.5952 / 67.7 | element 8 |
| 14 | -75 | 2 | 1.8052 / 25.4 | element 9 |
| 15 | 50 | 17.823853 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.8 | mm | 0.111 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the pupil is at the observer's eye, 20.3 behind surface 15 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.

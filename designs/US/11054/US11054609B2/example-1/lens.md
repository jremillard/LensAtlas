# Eyepiece, 9 elements, 26.4 mm

- lens: US11054609B2/example-1
- source: US11054609B2
- example: Example 1, in text.md
- type: eyepiece
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.4
- f_number: not given
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by NIKON VISION CO., LTD. from the patent "Binoculars and ocular lens". It has 9
elements with spherical surfaces only. The focal length is 26.4 mm, with a half field of 36.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 8 | 1.795 / 45.3 | element 1 |
| 2 | 52.8 | 3 | 1.7015 / 41.2 | element 2 |
| 3 | 15.2 | 6.9 | air |  |
| 4 | infinity | 1.5 | 1.4978 / 82.5 | element 3 |
| 5 | 52.8 | 22.3 | air |  |
| 6 | -28 | 2.5 | 1.8052 / 25.4 | element 4 |
| 7 | -102 | 10.2 | 1.755 / 52.3 | element 5 |
| 8 | -30 | 0.5 | air |  |
| 9 | 206.5 | 9.2 | 1.7292 / 54.7 | element 6 |
| 10 | -63.8 | 0.5 | air |  |
| 11 | 61.5 | 7.5 | 1.7292 / 54.7 | element 7 |
| 12 | -392 | 0.5 | air |  |
| 13 | 30 | 12.5 | 1.5932 / 67.9 | element 8 |
| 14 | -61.5 | 2 | 1.7174 / 29.5 | element 9 |
| 15 | 35 | 16.793578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.4 | mm | 0.106 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the pupil is at the observer's eye, 18.6 behind surface 15 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.

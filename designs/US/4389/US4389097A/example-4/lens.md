# Eyepiece, 5 elements, 63.235 mm

- lens: US4389097A/example-4
- source: US4389097A
- example: Example 4, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 63.235
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Ocular optical system". It has 5
elements with spherical surfaces only. The focal length is 63.235 mm.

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
| 1 | -70 | 0.8 | 1.74077 / 27.8 | element 1 |
| 2 | 116.372 | 2.73 | air |  |
| 3 | -100 | 2.27 | 1.883 / 40.8 | element 2 |
| 4 | -33.3 | 0.2 | air |  |
| 5 | 47.48 | 3.41 | 1.8044 / 47.4 | element 3 |
| 6 | -62.24 | 3.75 | air |  |
| 7 | -69.147 | 0.8 | 1.78472 / 25.7 | element 4 |
| 8 | 82 | 1.18 | air |  |
| 9 | infinity | 81.09 | 1.51633 / 64.1 |  |
| 10 | infinity | 1 | air |  |
| 11 | 78 | 3.5 | 1.80518 / 25.4 | element 5 |
| 12 | infinity | 1.569624 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 63.235 | mm | 0.253 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

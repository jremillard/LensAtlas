# Converter lens, 7 elements, -100 mm

- lens: US4239340A/embodiment-4
- source: US4239340A
- example: Embodiment 4, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Minolta Camera Kabushiki Kaisha from the patent "Conversion lens system". It has
7 elements with spherical surfaces only. The focal length is -100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.369 | 1.557 | 1.7725 / 49.8 | element 1 |
| 2 | 20.641 | 1.765 | air |  |
| 3 | 33.613 | 6.488 | 1.5927 / 35.3 | element 2 |
| 4 | -37.957 | 1.817 | air |  |
| 5 | -33.94 | 2.595 | 1.7725 / 49.8 | element 3 |
| 6 | 26.1 | 8.954 | 1.5407 / 46.8 | element 4 |
| 7 | -34.219 | 1.298 | air |  |
| 8 | -38.141 | 1.557 | 1.744 / 44.9 | element 5 |
| 9 | 198.025 | 6.669 | air |  |
| 10 | 448.88 | 11.938 | 1.4875 / 70.1 | element 6 |
| 11 | -24.693 | 0.195 | air |  |
| 12 | -173.043 | 1.946 | 1.805 / 41 | element 7 |
| 13 | 130.653 | -146.142645 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints 3.4 as the effective F-number. That is the one of the camera lens
  together with the converter, not of the converter alone.

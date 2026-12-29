# Converter lens, 7 elements, -100 mm

- lens: US4239340A/embodiment-1
- source: US4239340A
- example: Embodiment 1, in text.md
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
| 1 | 44.276 | 1.935 | 1.7425 / 52.5 | element 1 |
| 2 | 22.373 | 3.72 | air |  |
| 3 | 41.917 | 8.483 | 1.5927 / 35.3 | element 2 |
| 4 | -45.306 | 1.488 | air |  |
| 5 | -42.97 | 1.935 | 1.7725 / 49.8 | element 3 |
| 6 | 29.737 | 11.162 | 1.5407 / 46.8 | element 4 |
| 7 | -42.09 | 1.488 | air |  |
| 8 | -52.109 | 1.935 | 1.744 / 44.9 | element 5 |
| 9 | 393.49 | 5.305 | air |  |
| 10 | 563.01 | 13.692 | 1.4875 / 70.1 | element 6 |
| 11 | -27.467 | 0.223 | air |  |
| 12 | -108.51 | 2.232 | 1.805 / 41 | element 7 |
| 13 | 144.116 | -139.888998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent prints 2.8 as the effective F-number. That is the one of the camera lens
  together with the converter, not of the converter alone.

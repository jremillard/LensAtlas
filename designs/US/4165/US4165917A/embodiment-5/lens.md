# Endoscope objective, 5 elements, 4.392 mm

- lens: US4165917A/embodiment-5
- source: US4165917A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.392
- f_number: not given
- half_field_deg: 34.99
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for endoscopes". It
has 5 elements with spherical surfaces only. The focal length is 4.392 mm, with a half field of
34.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.99165 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.1 | 1.78472 / 25.76 | element 1 |
| 2 | -8.203 | 0.4 | 1.6935 / 53.33 | element 2 |
| 3 | 1.799 | 1.1 | air |  |
| 4 | infinity | 6.53 | 1.78831 / 47.39 |  |
| 5 | infinity | 2.91 | 1.80801 / 40.75 | element 3 |
| 6 | -4.965 | 0.66 | air |  |
| 7 | 25.579 | 3.17 | 1.65844 / 50.88 | element 4 |
| 8 | -2.978 | 0.78 | 1.80518 / 25.43 | element 5 |
| 9 | -20.868 | 11.890701 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.392 | mm | 0.0176 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- The image height 2.63. The place of the stop is not printed, so it can not be compared.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent calls the focal length used here "fo".

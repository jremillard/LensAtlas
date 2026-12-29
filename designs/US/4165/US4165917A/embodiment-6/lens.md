# Endoscope objective, 4 elements, 3.482 mm

- lens: US4165917A/embodiment-6
- source: US4165917A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.482
- f_number: not given
- half_field_deg: 29.69
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for endoscopes". It
has 4 elements with spherical surfaces only. The focal length is 3.482 mm, with a half field of
29.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.69165 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.78831 / 47.39 | element 1 |
| 2 | 1.296 | 0.3 | air |  |
| 3 | infinity | 7.46 | 1.78831 / 47.39 |  |
| 4 | infinity | 2.28 | 1.78179 / 37.09 | element 2 |
| 5 | -4.376 | 1.5 | air |  |
| 6 | 27.79 | 2.48 | 1.63854 / 55.42 | element 3 |
| 7 | -2.754 | 0.61 | 1.78472 / 25.76 | element 4 |
| 8 | -15.021 | 12.99413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.482 | mm | 0.0139 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.6435 | mm | 0.0131 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- The image height 1.8. The place of the stop is not printed, so it can not be compared.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent calls the focal length used here "fo".

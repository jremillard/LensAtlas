# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-7
- source: US5208702A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2486 | 1.883 / 40.78 | element 1 |
| 2 | 0.584 | 0.6133 | air |  |
| 3 | 3.4956 | 0.6906 | 1.7859 / 44.18 | element 2 |
| 4 | -1.1967 | 0.0663 | air |  |
| 5 | infinity | 0.221 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0166 | air |  |
| 7 | infinity | 0.6077 | 1.52 / 74 |  |
| 8 | infinity | 0.4807 | air |  |
| 9 | 6.0669 | 0.7238 | 1.60311 / 60.7 | element 3 |
| 10 | -0.847 | 0.1989 | 1.84666 / 23.78 | element 4 |
| 11 | -2.2459 | 0.8729 | air |  |
| 12 | 2.7182 | 0.453 | 1.72916 / 54.68 | element 5 |
| 13 | infinity | 0.8287 | 1.54814 / 45.78 |  |
| 14 | infinity | 0.221 | 1.52287 / 59.89 |  |
| 15 | infinity | -0.095905 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

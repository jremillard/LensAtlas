# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-6
- source: US5208702A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 70.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2843 | 1.883 / 40.78 | element 1 |
| 2 | 0.6347 | 0.7392 | air |  |
| 3 | 7.1449 | 0.7168 | 1.883 / 40.78 | element 2 |
| 4 | -1.3822 | 0.0758 | air |  |
| 5 | infinity | 0.4972 | air | stop |
| 6 | infinity | 0.9476 | 1.52 / 74 |  |
| 7 | infinity | 0.1315 | air |  |
| 8 | 7.014 | 0.8552 | 1.60729 / 59.38 | element 3 |
| 9 | -0.9595 | 0.2211 | 1.84666 / 23.78 | element 4 |
| 10 | -2.2867 | 0.7169 | air |  |
| 11 | 3.2304 | 0.5054 | 1.72916 / 54.68 | element 5 |
| 12 | infinity | 0.9476 | 1.54814 / 45.78 |  |
| 13 | infinity | 0.2527 | 1.52287 / 59.89 |  |
| 14 | infinity | -0.080901 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

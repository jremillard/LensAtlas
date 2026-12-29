# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-5
- source: US5208702A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.19 | 1.883 / 40.78 | element 1 |
| 2 | 0.4434 | 0.3463 | air |  |
| 3 | 1.9976 | 0.5313 | 1.816 / 46.62 | element 2 |
| 4 | -0.8853 | 0.0507 | air |  |
| 5 | infinity | 0.3322 | air | stop |
| 6 | infinity | 0.6332 | 1.52 / 74 |  |
| 7 | infinity | 0.1544 | air |  |
| 8 | 4.1812 | 0.5566 | 1.65844 / 50.86 | element 3 |
| 9 | -0.5992 | 0.1562 | 1.84666 / 23.78 | element 4 |
| 10 | -3.0162 | 0.7576 | air |  |
| 11 | 1.988 | 0.3377 | 1.72916 / 54.68 | element 5 |
| 12 | infinity | 0.6332 | 1.54814 / 45.78 |  |
| 13 | infinity | 0.1688 | 1.52287 / 59.89 |  |
| 14 | infinity | -0.14431 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

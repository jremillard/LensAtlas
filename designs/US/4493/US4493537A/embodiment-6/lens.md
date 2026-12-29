# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-6
- source: US4493537A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 57.85
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 57.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 57.855 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3968 | 0.4938 | 1.58913 / 60.97 | element 1 |
| 2 | 0.8374 | 0.9877 | air |  |
| 3 | infinity | 0.6173 | air | stop |
| 4 | -62.3951 | 1.0494 | 1.6968 / 55.52 | element 2 |
| 5 | -2.4077 | 0.1235 | air |  |
| 6 | 7.1414 | 1.111 | 1.51728 / 69.56 | element 3 |
| 7 | -3.0005 | 0.1236 | air |  |
| 8 | 2.6126 | 1.7284 | 1.618 / 63.38 | element 4 |
| 9 | -1.6088 | 0.4321 | 1.84666 / 23.9 | element 5 |
| 10 | -796.822 | 0.799629 | air | to the image |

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

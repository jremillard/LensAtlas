# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-8
- source: US5208702A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2231 | 1.883 / 40.78 | element 1 |
| 2 | 0.4993 | 0.4462 | air |  |
| 3 | 4.0957 | 0.6842 | 1.7725 / 49.66 | element 2 |
| 4 | -0.944 | 0.1983 | air |  |
| 5 | infinity | 0.4958 | air | stop |
| 6 | infinity | 0.7437 | 1.52 / 74 |  |
| 7 | infinity | 0.3619 | air |  |
| 8 | 2.4254 | 0.6941 | 1.58913 / 60.97 | element 3 |
| 9 | -0.9856 | 0.1785 | 1.84666 / 23.78 | element 4 |
| 10 | -5.4442 | 0.4264 | air |  |
| 11 | 2.4616 | 0.3966 | 1.7725 / 49.66 | element 5 |
| 12 | infinity | 0.9271 | 1.54814 / 45.78 |  |
| 13 | infinity | 0.1983 | 1.52287 / 59.89 |  |
| 14 | infinity | -0.108969 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

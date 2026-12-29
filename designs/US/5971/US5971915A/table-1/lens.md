# Endoscope objective, 5 elements, 1 mm

- lens: US5971915A/table-1
- source: US5971915A
- example: Table 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Stereoscopic endoscope". It
has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.384 | 1.883 / 40.9 | element 1 |
| 2 | 0.641 | 1.603 | air |  |
| 3 | 10.093 | 0.769 | 1.8052 / 25.4 | element 2 |
| 4 | infinity | 0.038 | air | stop |
| 5 | infinity | 1.071 | 1.713 / 53.9 | element 3 |
| 6 | -4.489 | 0.192 | air |  |
| 7 | 2.274 | 1.279 | 1.6204 / 60.3 | element 4 |
| 8 | -1.757 | 0.384 | 1.8052 / 25.4 | element 5 |
| 9 | -5.128 | 0.672 | air |  |
| 10 | infinity | 4.511 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.137474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is on the flat rear face of the second lens.

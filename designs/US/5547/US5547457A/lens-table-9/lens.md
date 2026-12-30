# Endoscope objective, 6 elements, 1 mm

- lens: US5547457A/lens-table-9
- source: US5547457A
- example: Lens table 9, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 60.34
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 60.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.344 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5263 | 1.883 / 40.78 | element 1 |
| 2 | 2.1544 | 0.6433 | air |  |
| 3 | infinity | 0.1754 | air |  |
| 4 | infinity | 6.4327 | 1.883 / 40.78 |  |
| 5 | infinity | 0.0585 | air |  |
| 6 | 5.5731 | 0.5848 | 1.84666 / 23.78 | element 2 |
| 7 | infinity | 0.4327 | air |  |
| 8 | infinity | 0.0351 | air | stop |
| 9 | infinity | 0.5848 | 1.51633 / 64.15 | element 3 |
| 10 | -46.7626 | 0.4912 | air |  |
| 11 | infinity | 0.4678 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.2339 | air |  |
| 13 | infinity | 0.8187 | 1.51633 / 64.15 | element 4 |
| 14 | -3.6912 | 0.269 | air |  |
| 15 | 2.9041 | 1.9415 | 1.7725 / 49.66 | element 5 |
| 16 | -2.9041 | 0.4094 | 1.78472 / 25.68 | element 6 |
| 17 | 9.2398 | 0.7135 | air |  |
| 18 | infinity | 0.7368 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.080783 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

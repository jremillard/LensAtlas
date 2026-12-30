# Endoscope objective, 4 elements, 0.5 mm

- lens: US4984878A/lens-table-2
- source: US4984878A
- example: Lens table 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Ojective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 0.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.2345 behind surface 2, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.357 | 1.8155 / 44.4 | element 1 |
| 2 | 0.794 | 0.469 | air |  |
| 3 | infinity | 0.816 | 1.7725 / 49.6 | element 2 |
| 4 | -0.729 | 0.398 | air |  |
| 5 | 0.85 | 0.684 | 1.60738 / 56.7 | element 3 |
| 6 | -0.85 | 0.565 | 1.80518 / 25.4 | element 4 |
| 7 | infinity | 0.000697 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text puts it between the first and the second lens, without a distance. The middle of
  the space is taken.

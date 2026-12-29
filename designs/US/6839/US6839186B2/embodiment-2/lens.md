# Camera lens, 7 elements, 100 mm

- lens: US6839186B2/embodiment-2
- source: US6839186B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Large numerical aperture objective
lens and night vision optical device using the same". It has 7 elements with spherical surfaces
only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.991 | 7.59 | 1.603 / 60.6 | element 1 |
| 2 | 540.47 | 0.56 | air |  |
| 3 | 48.226 | 10.37 | 1.603 / 60.6 | element 2 |
| 4 | 122.62 | 0.65 | air |  |
| 5 | 48.351 | 3.24 | 1.805 / 25.4 | element 3 |
| 6 | 29.314 | 11.19 | 1.658 / 50.9 | element 4 |
| 7 | 60.772 | 11.18 | air |  |
| 8 | 175.09 | 2.03 | 1.805 / 25.4 | element 5 |
| 9 | 26.165 | 50.07 | air |  |
| 10 | 19.786 | 7.78 | 1.786 / 44.2 | element 6 |
| 11 | -136.36 | 3.81 | 1.648 / 33.8 | element 7 |
| 12 | 26.236 | 6.95 | air |  |
| 13 | infinity | 5.05 | 1.487 / 70.4 |  |
| 14 | infinity | 0.209479 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

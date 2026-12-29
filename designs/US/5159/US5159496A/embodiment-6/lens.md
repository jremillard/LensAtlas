# Camera lens, 5 elements, 100 mm

- lens: US5159496A/embodiment-6
- source: US5159496A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Dainippon Screen Mfg. Co., Ltd. from the patent "Lens system with four meniscus
lenses made of anomalous dispersion glass". It has 5 elements with spherical surfaces only. The
focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.6 | 3 | 1.64209 | element 1 |
| 2 | -98 | 0.01 | air |  |
| 3 | -98.8 | 19.9 | 1.63316 | element 2 |
| 4 | -40.4 | 0.2 | air |  |
| 5 | -680 | 7 | 1.72944 | element 3 |
| 6 | -112 | 0.2 | air |  |
| 7 | infinity | 8 | 1.72944 | element 4 |
| 8 | -84 | 0.01 | air |  |
| 9 | -84 | 4 | 1.64209 | element 5 |
| 10 | -198.926 | 132.019076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

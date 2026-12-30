# Microscope objective, 7 elements, 392.7 mm

- lens: US6366398B1/table-3
- source: US6366398B1
- example: Table 3, in text.md
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 392.7
- numerical_aperture: 0.025
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.5

## Description

A microscope objective by Nikon Corporation from the patent "Observation apparatus". It has 7
elements with spherical surfaces only. The focal length is 392.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 7.8 from surface 1.
- Stop: 56.42 behind surface 11, calculated.
- Numerical aperture at the object 0.025.
- Field: object heights up to 25.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.364 | 7.5 | 1.796681 / 45.37 | element 1 |
| 2 | 299.253 | 0.2 | air |  |
| 3 | 58.487 | 9 | 1.787971 / 47.47 | element 2 |
| 4 | -1000.58 | 3 | 1.75692 / 31.62 | element 3 |
| 5 | 63.39 | 25.1 | air |  |
| 6 | -74.523 | 2 | 1.651599 / 58.5 | element 4 |
| 7 | 13.54 | 4.6 | 1.804581 / 25.5 | element 5 |
| 8 | 18.3 | 118.8 | air |  |
| 9 | -280.994 | 4 | 1.6172 / 54.01 | element 6 |
| 10 | -32.369 | 2 | 1.75692 / 31.62 | element 7 |
| 11 | -56.067 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.7 | mm | 1.57 | printed | lens table of Table 3 in text.md |
| object | distance from the object to surface 1 for parallel light |  | 7.8 | mm | 0.05 | printed | lens table of Table 3 in text.md |
| total | distance from the object to the last surface |  | 184 | mm | 0.05 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints the entrance pupil at infinity, so the chief rays at the object are
  parallel to the axis and the stop lies in the back focal plane of the whole lens.
- A weak objective of a microscope for looking at large fields: a changeable front part (elements 1
  to 5) and an additional lens (elements 6 and 7) that stays in the stand. The magnification of -0.5
  belongs to the tube lens of the patent.

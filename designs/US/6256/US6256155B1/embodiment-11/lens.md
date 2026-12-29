# Endoscope objective, 3 elements, 1.113 mm, f/5.25

- lens: US6256155B1/embodiment-11
- source: US6256155B1
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.113
- f_number: 5.25
- half_field_deg: 59.9
- magnification: -0.1011
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system". It
has 3 elements with spherical surfaces only. The focal length is 1.113 mm at f/5.25, with a half
field of 59.9 degrees. It is used at a magnification of -0.1011.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 2 | 1.3106 | 0.6564 | air |  |
| 3 | infinity | 4.688 | 1.883 / 40.76 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | -10.7273 | 0.5473 | 1.51633 / 64.14 | element 2 |
| 7 | -2.1047 | 0.268 | air |  |
| 8 | 3.9808 | 0.596 | 1.51633 / 64.14 | element 3 |
| 9 | -4.8617 | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 1 | 1.494 / 75 |  |
| 13 | infinity | 2.0324 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.04524843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.113 | mm | 0.006 | printed | lens table of Embodiment 11 in text.md |
| ih | image height of the chief ray, magnitude | 59.9 deg | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.

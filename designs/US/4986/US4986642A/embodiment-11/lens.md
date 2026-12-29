# Endoscope objective, 7 elements, 1 mm, f/6.8

- lens: US4986642A/embodiment-11
- source: US4986642A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.8
- half_field_deg: 35.55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/6.8, with a half field of 35.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0989 | 1.883 / 40.78 | element 1 |
| 2 | 0.3198 | 0.1369 | air |  |
| 3 | 0.7682 | 0.0989 | 1.72825 / 28.46 | element 2 |
| 4 | 11.9171 | 0.0198 | air |  |
| 5 | infinity | 0.0989 | 1.72825 / 28.46 | element 3 |
| 6 | -0.5935 | 0.0989 | 1.72916 / 54.68 | element 4 |
| 7 | infinity | 0.1697 | air |  |
| 8 | infinity | 0.0198 | air | stop |
| 9 | 0.731 | 0.1978 | 1.51633 / 64.15 | element 5 |
| 10 | -0.6141 | 0.0198 | air |  |
| 11 | 2.6598 | 0.1385 | 1.51633 / 64.15 | element 6 |
| 12 | -0.6012 | 0.0893 | air |  |
| 13 | -0.3604 | 0.1187 | 1.84666 / 23.78 | element 7 |
| 14 | -1.1869 | 0.0791 | air |  |
| 15 | infinity | 0.5935 | 1.51633 / 64.15 |  |
| 16 | infinity | 1.6815 | 1.68893 / 31.08 |  |
| 17 | infinity | 0.2967 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.186758 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

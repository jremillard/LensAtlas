# Endoscope objective, 5 elements, 1 mm, f/7.6

- lens: US4986642A/embodiment-9
- source: US4986642A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.6
- half_field_deg: 39.65
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/7.6, with a half field of 39.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1149 | 1.51633 / 64.15 | element 1 |
| 2 | 0.4898 | 0.9699 | air |  |
| 3 | infinity | 0.1149 | 1.54869 / 45.55 |  |
| 4 | infinity | 0.1126 | 1.7859 / 44.18 | element 2 |
| 5 | -1.5407 | 0.0689 | air |  |
| 6 | infinity | 0.2297 | 1.51633 / 64.15 | stop |
| 7 | infinity | 0.1149 | air |  |
| 8 | 1.6505 | 0.2527 | 1.56384 / 60.69 | element 3 |
| 9 | -0.6492 | 0.1122 | air |  |
| 10 | -0.5428 | 0.1149 | 1.72825 / 28.46 | element 4 |
| 11 | 9.0796 | 0.1149 | 1.72916 / 54.68 | element 5 |
| 12 | -1.5806 | 0.1654 | air |  |
| 13 | infinity | 0.6892 | 1.54869 / 45.55 |  |
| 14 | infinity | 2.0216 | 1.68893 / 31.08 |  |
| 15 | infinity | 0.1263 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.18139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

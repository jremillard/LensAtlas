# Endoscope objective, 6 elements, 1 mm, f/8.7

- lens: US4986642A/embodiment-4
- source: US4986642A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8.7
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 6 elements with
spherical surfaces only. The focal length is 1 mm at f/8.7, with a half field of 39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1138 | 1.883 / 40.78 | element 1 |
| 2 | 0.4116 | 0.1434 | air |  |
| 3 | 0.7405 | 0.3301 | 1.72825 / 28.46 | element 2 |
| 4 | -0.5552 | 0.0911 | 1.72916 / 54.68 | element 3 |
| 5 | 1.5126 | 0.0455 | air |  |
| 6 | infinity | 0.3415 | 1.51633 / 64.15 |  |
| 7 | infinity | 0.0455 | air | stop |
| 8 | infinity | 0.1707 | 1.51633 / 64.15 | element 4 |
| 9 | -0.6941 | 0.148 | air |  |
| 10 | 1.4316 | 0.2504 | 1.51633 / 64.15 | element 5 |
| 11 | -0.7847 | 0.1366 | air |  |
| 12 | -0.6779 | 0.0911 | 1.84666 / 23.88 | element 6 |
| 13 | -1.4783 | 0.148 | air |  |
| 14 | infinity | 0.7967 | 1.54869 / 45.55 |  |
| 15 | infinity | 1.4466 | 1.68893 / 31.08 |  |
| 16 | infinity | 0.0046 | air |  |
| 17 | infinity | 0.5566 | 1.68893 / 31.08 |  |
| 18 | infinity | -0.095176 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: the thickness of surface 5 is printed as 0.455 and taken as 0.0455 and the
  thickness of surface 7 is printed as 0.455 and taken as 0.0455. As printed, the focal length does
  not follow from the table. A program tried every single wrong digit, lost sign and shifted decimal
  point and pairs of them. This is the change that gives the printed focal length and the sharpest
  picture.

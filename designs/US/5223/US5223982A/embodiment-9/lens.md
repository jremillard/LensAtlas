# Endoscope objective, 3 elements, 1 mm, f/4.3

- lens: US5223982A/embodiment-9
- source: US5223982A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.3
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/4.3, with
a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3284 | 1.883 / 40.78 | element 1 |
| 2 | 1.0635 | 0.8128 | air |  |
| 3 | 1.7391 | 0.821 | 1.883 / 40.78 | element 2 |
| 4 | -7.8275 | 0.4105 | air |  |
| 5 | infinity | 0.0246 | air | stop |
| 6 | 6.226 | 0.5114 | 1.72916 / 54.68 | element 3 |
| 7 | -1.7509 | 0.0162 | air |  |
| 8 | infinity | 0.509 | 1.52 / 74 |  |
| 9 | infinity | 0.0246 | air |  |
| 10 | infinity | 0.3284 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.3801 | air |  |
| 12 | infinity | 0.821 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.053918 | air | to the image |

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

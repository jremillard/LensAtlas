# Endoscope objective, 5 elements, 1 mm, f/6.7

- lens: US4986642A/embodiment-13
- source: US4986642A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.7
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 5 elements with
spherical surfaces only. The focal length is 1 mm at f/6.7, with a half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1173 | 1.883 / 40.78 | element 1 |
| 2 | 0.5713 | 0.4774 | air |  |
| 3 | 1.4113 | 0.4928 | 1.51742 / 52.41 | element 2 |
| 4 | -1.0827 | 0.0705 | air |  |
| 5 | infinity | 0.6102 | 1.51633 / 64.15 | stop |
| 6 | infinity | 0.2323 | air |  |
| 7 | 2.5203 | 0.1619 | 1.72825 / 28.46 | element 3 |
| 8 | 0.8214 | 0.3755 | 1.72916 / 54.68 | element 4 |
| 9 | -0.9814 | 0.1643 | air |  |
| 10 | -0.7474 | 0.1173 | 1.78472 / 25.71 | element 5 |
| 11 | -1.9794 | 0.0939 | air |  |
| 12 | infinity | 0.8214 | 1.56138 / 45.18 |  |
| 13 | infinity | 0.2347 | 1.51633 / 64.15 |  |
| 14 | infinity | 1.2204 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.141968 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

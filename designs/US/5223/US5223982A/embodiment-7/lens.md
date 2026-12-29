# Endoscope objective, 3 elements, 1 mm, f/4.29

- lens: US5223982A/embodiment-7
- source: US5223982A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.29
- half_field_deg: 58
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/4.29,
with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.55 | 1.883 / 40.78 | element 1 |
| 2 | 0.9454 | 1.23 | air |  |
| 3 | 4.0175 | 0.86 | 1.883 / 40.78 | element 2 |
| 4 | -2.6882 | 0.4 | air |  |
| 5 | 33.6773 | 1.03 | 1.72916 / 54.68 | element 3 |
| 6 | -2.3068 | 0.02 | air |  |
| 7 | infinity | 0.56 | 1.52 / 74 | stop |
| 8 | infinity | 0.03 | air |  |
| 9 | infinity | 0.36 | 1.52287 / 59.89 |  |
| 10 | infinity | 0.8 | air |  |
| 11 | infinity | 0.94 | 1.51633 / 64.15 |  |
| 12 | infinity | -0.055681 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

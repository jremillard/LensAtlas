# Endoscope objective, 7 elements, 1 mm, f/6.6

- lens: US4986642A/embodiment-12
- source: US4986642A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.6
- half_field_deg: 34.75
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/6.6, with a half field of 34.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0961 | 1.883 / 40.78 | element 1 |
| 2 | 0.5274 | 0.3228 | air |  |
| 3 | -19.289 | 0.2947 | 1.883 / 40.78 | element 2 |
| 4 | -68.9735 | 0.0258 | air |  |
| 5 | 1.2365 | 0.25 | 1.64769 / 33.8 | element 3 |
| 6 | 8.793 | 0.3015 | air |  |
| 7 | 2.3531 | 0.3077 | 1.51633 / 64.15 | element 4, stop |
| 8 | -0.9412 | 0.1154 | 1.84666 / 23.78 | element 5 |
| 9 | -1.1878 | 0.0192 | air |  |
| 10 | 2.7473 | 0.2966 | 1.51633 / 64.15 | element 6 |
| 11 | -1.1497 | 0.2049 | air |  |
| 12 | -0.6852 | 0.2324 | 1.8833 / 40.78 | element 7 |
| 13 | -1.1725 | 0.1291 | air |  |
| 14 | infinity | 2.8846 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.172824 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

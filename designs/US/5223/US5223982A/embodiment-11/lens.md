# Endoscope objective, 3 elements, 1 mm, f/4.24

- lens: US5223982A/embodiment-11
- source: US5223982A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.24
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/4.24,
with a half field of 50 degrees.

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
| 1 | infinity | 0.332 | 1.883 / 40.78 | element 1 |
| 2 | 1.0944 | 0.8216 | air |  |
| 3 | 1.485 | 0.8299 | 1.834 / 37.16 | element 2 |
| 4 | -4.8373 | 0.3734 | air |  |
| 5 | infinity | 0.1826 | air | stop |
| 6 | 11.1197 | 0.5228 | 1.816 / 46.62 | element 3 |
| 7 | -2.038 | 0.0166 | air |  |
| 8 | infinity | 0.5145 | 1.52 / 74 |  |
| 9 | infinity | 0.0249 | air |  |
| 10 | infinity | 0.332 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.1411 | air |  |
| 12 | infinity | 0.8299 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.050798 | air | to the image |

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

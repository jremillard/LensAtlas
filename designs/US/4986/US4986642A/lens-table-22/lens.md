# Endoscope objective, 7 elements, 1 mm, f/5

- lens: US4986642A/lens-table-22
- source: US4986642A
- example: Lens table 22, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/5, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1839 | 1.883 / 40.78 | element 1 |
| 2 | 0.7822 | 1.1873 | air |  |
| 3 | 11.7683 | 0.3704 | 1.7859 / 44.18 | element 2 |
| 4 | 1.275 | 0.9194 | 1.64769 / 33.8 | element 3 |
| 5 | -1.611 | 0 | air |  |
| 6 | infinity | 0.2443 | air | stop |
| 7 | infinity | 0.1313 | 1.51633 / 64.15 |  |
| 8 | infinity | 0.3152 | air |  |
| 9 | 4.0305 | 0.3677 | 1.53256 / 45.91 | element 4 |
| 10 | -0.943 | 0.1313 | 1.84666 / 23.78 | element 5 |
| 11 | -1.5808 | 0.0263 | air |  |
| 12 | 1.8529 | 0.415 | 1.72916 / 54.68 | element 6 |
| 13 | -1.8529 | 0.1313 | 1.72825 / 28.46 | element 7 |
| 14 | 1.2774 | 0.3888 | air |  |
| 15 | infinity | 0.6751 | 1.54869 / 45.55 |  |
| 16 | infinity | 0.394 | 1.51633 / 64.15 |  |
| 17 | infinity | 2.0273 | 1.695 / 42.16 |  |
| 18 | infinity | 0.0005 | air |  |
| 19 | infinity | 0.2842 | 1.695 / 42.16 |  |
| 20 | infinity | 0.0004 | air |  |
| 21 | infinity | 0.1313 | 1.51633 / 64.15 |  |
| 22 | infinity | -0.177323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

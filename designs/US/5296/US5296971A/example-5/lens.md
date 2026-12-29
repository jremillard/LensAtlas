# Endoscope objective, 4 elements, 1 mm, f/3.57

- lens: US5296971A/example-5
- source: US5296971A
- example: Example 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.57
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.57,
with a half field of 83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 83.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3893 | 1.883 / 40.78 | element 1 |
| 2 | 0.7628 | 0.737 | air |  |
| 3 | 3.691 | 1.4798 | 1.72916 / 54.68 | element 2 |
| 4 | -1.562 | 0.1025 | air |  |
| 5 | infinity | 0.4098 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0307 | air |  |
| 7 | infinity | 0.6352 | 1.52 / 74 |  |
| 8 | infinity | 0.1025 | air |  |
| 9 | 2.4812 | 1.0767 | 1.6968 / 55.52 | element 3 |
| 10 | -1.0166 | 0.2697 | 1.84666 / 23.78 | element 4 |
| 11 | -5.3022 | 0.1025 | air |  |
| 12 | infinity | 0.4098 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.4503 | air |  |
| 14 | infinity | 1.0246 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.074158 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

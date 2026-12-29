# Endoscope objective, 4 elements, 1 mm, f/6.55

- lens: US5296971A/example-2
- source: US5296971A
- example: Example 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.55
- half_field_deg: 56.25
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/6.55,
with a half field of 56.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3557 | 1.8833 / 40.78 | element 1 |
| 2 | 0.7148 | 0.8892 | air |  |
| 3 | 1.675 | 0.7592 | 1.68893 / 31.08 | element 2 |
| 4 | -1.675 | 0.0611 | air |  |
| 5 | infinity | 0.2371 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0178 | air |  |
| 7 | infinity | 0.3675 | 1.52 / 74 |  |
| 8 | infinity | 0.0178 | air |  |
| 9 | infinity | 0.5928 | 1.6968 / 55.52 | element 3 |
| 10 | -0.5928 | 0.2371 | 1.84666 / 23.78 | element 4 |
| 11 | -1.6857 | 0.0593 | air |  |
| 12 | infinity | 0.2371 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.8628 | air |  |
| 14 | infinity | 1.2448 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.118801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Endoscope objective, 6 elements, 0.44 mm, f/2.99

- lens: US10101575B2/example-9
- source: US10101575B2
- example: Example 9, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.44
- f_number: 2.99
- half_field_deg: 87.2
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Endoscope objective optical system".
It has 6 elements with spherical surfaces only. The focal length is 0.44 mm at f/2.99, with a half
field of 87.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.427 | 0.54 | air |  |
| 3 | 2.638 | 0.3 | 1.883 / 40.76 | element 2 |
| 4 | 0.65 | 0.6 | 1.62004 / 36.26 | element 3 |
| 5 | -0.729 | 0.02 | air |  |
| 6 | infinity | 0.01 | air | stop |
| 7 | infinity | 0.44 | air |  |
| 8 | 1.562 | 0.75 | 1.72916 / 54.68 | element 4 |
| 9 | -0.8 | 0.2 | 1.95906 / 17.47 | element 5 |
| 10 | -2.453 | 0.02 | air |  |
| 11 | 7.876 | 0.3 | 1.51633 / 64.14 | element 6 |
| 12 | -5.104 | 0.06 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0 | 1.513 / 64.01 |  |
| 15 | infinity | 0.5 | 1.5051 / 63.26 |  |
| 16 | infinity | -0.007842 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.44 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

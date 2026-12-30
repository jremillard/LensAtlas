# Endoscope objective, 4 elements, 1 mm, f/4.69

- lens: US9775494B2/example-11
- source: US9775494B2
- example: Example 11, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.69
- half_field_deg: 49.83
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical
system and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/4.69, with a half field of 49.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.83 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7151 | 1.883 / 40.76 | element 1 |
| 2 | 1.6305 | 1.2317 | air |  |
| 3 | infinity | 0.7151 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.0715 | air |  |
| 5 | infinity | 4.1421 | 1.883 / 40.76 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.2647 | air | stop |
| 8 | 5.3567 | 1.002 | 1.755 / 52.32 | element 2 |
| 9 | -4.4586 | 0.1073 | air |  |
| 10 | infinity | 1.0726 | 1.521 / 65.13 |  |
| 11 | infinity | 0.143 | air |  |
| 12 | 3.4196 | 1.9581 | 1.72916 / 54.68 | element 3 |
| 13 | -1.6984 | 0.5363 | 1.92286 / 18.9 | element 4 |
| 14 | -15.0024 | 0.6204 | air |  |
| 15 | infinity | 0.6257 | 1.883 / 40.76 |  |
| 16 | infinity | 0.0179 | 1.513 / 64 |  |
| 17 | infinity | 0.7151 | 1.61062 / 50.49 |  |
| 18 | infinity | -0.037783 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent puts the image on surface 18. That is for a near object, whose distance is not printed.
  For an object at infinity the paraxial focus lies a little in front of it.

# Endoscope objective, 4 elements, 1 mm, f/3.91

- lens: US9775494B2/example-8
- source: US9775494B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.91
- half_field_deg: 49.87
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical
system and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/3.91, with a half field of 49.87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.868 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6025 | 1.7682 / 71.79 | element 1 |
| 2 | 1.2469 | 0.9706 | air |  |
| 3 | infinity | 0.6025 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.0603 | air |  |
| 5 | infinity | 3.4902 | 1.8061 / 40.92 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.2007 | air | stop |
| 8 | 4.3747 | 0.8191 | 1.755 / 52.32 | element 2 |
| 9 | -3.9694 | 0.0904 | air |  |
| 10 | infinity | 0.9038 | 1.521 / 65.13 |  |
| 11 | infinity | 0.1205 | air |  |
| 12 | 2.3851 | 1.6115 | 1.58913 / 61.14 | element 3 |
| 13 | -1.6658 | 0.4519 | 1.92286 / 18.9 | element 4 |
| 14 | -17.1437 | 0.6244 | air |  |
| 15 | infinity | 0.5272 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.0151 | 1.513 / 64 |  |
| 17 | infinity | 0.6025 | 1.61062 / 50.49 |  |
| 18 | infinity | -0.044928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent puts the image on surface 18. That is for a near object, whose distance is not printed.
  For an object at infinity the paraxial focus lies a little in front of it.

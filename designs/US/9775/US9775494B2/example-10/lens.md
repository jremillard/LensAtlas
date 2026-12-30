# Endoscope objective, 4 elements, 1 mm, f/4.83

- lens: US9775494B2/example-10
- source: US9775494B2
- example: Example 10, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.83
- half_field_deg: 49.71
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical
system and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/4.83, with a half field of 49.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.712 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7091 | 1.883 / 40.76 | element 1 |
| 2 | 1.5748 | 1.2402 | air |  |
| 3 | infinity | 0.7091 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.0709 | air |  |
| 5 | infinity | 4.1075 | 1.883 / 40.76 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.3344 | air | stop |
| 8 | 4.7563 | 1.4638 | 1.755 / 52.32 | element 2 |
| 9 | -4.7563 | 0.1064 | air |  |
| 10 | infinity | 1.0636 | 1.521 / 65.13 |  |
| 11 | infinity | 0.1418 | air |  |
| 12 | 2.6909 | 1.7969 | 1.58913 / 61.14 | element 3 |
| 13 | -2.0324 | 0.5318 | 1.92286 / 18.9 | element 4 |
| 14 | -12.6152 | 0.6184 | air |  |
| 15 | infinity | 0.6205 | 1.883 / 40.76 |  |
| 16 | infinity | 0.0177 | 1.513 / 64 |  |
| 17 | infinity | 0.7091 | 1.61062 / 50.49 |  |
| 18 | infinity | -0.038044 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent puts the image on surface 18. That is for a near object, whose distance is not printed.
  For an object at infinity the paraxial focus lies a little in front of it.

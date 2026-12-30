# Endoscope objective, 4 elements, 1 mm, f/5.38

- lens: US9775494B2/example-3
- source: US9775494B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.38
- half_field_deg: 46.85
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Oblique-viewing objective optical
system and endoscope for oblique viewing using the same". It has 4 elements with spherical surfaces
only. The focal length is 1 mm at f/5.38, with a half field of 46.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.852 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5774 | 1.883 / 40.76 | element 1 |
| 2 | 1.2959 | 0.9238 | air |  |
| 3 | infinity | 0.5774 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.0577 | air |  |
| 5 | infinity | 3.3446 | 1.883 / 40.76 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.1877 | air | stop |
| 8 | 4.206 | 1.282 | 1.7725 / 49.6 | element 2 |
| 9 | -4.206 | 0.0866 | air |  |
| 10 | infinity | 0.8661 | 1.521 / 65.13 |  |
| 11 | infinity | 0.1155 | air |  |
| 12 | 2.2312 | 1.657 | 1.58913 / 61.14 | element 3 |
| 13 | -1.493 | 0.433 | 1.92286 / 18.9 | element 4 |
| 14 | -25.0484 | 0.6461 | air |  |
| 15 | infinity | 0.5774 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.0144 | 1.513 / 64 |  |
| 17 | infinity | 0.5774 | 1.61062 / 50.49 |  |
| 18 | infinity | -0.046964 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent puts the image on surface 18. That is for a near object, whose distance is not printed.
  For an object at infinity the paraxial focus lies a little in front of it.

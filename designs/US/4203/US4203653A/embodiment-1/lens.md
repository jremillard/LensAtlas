# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4203653A/embodiment-1
- source: US4203653A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Inverted telephoto type wide angle lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.266 | 0.07 | 1.67025 / 57.5 | element 1 |
| 2 | 0.525 | 0.576 | air |  |
| 3 | 0.825 | 0.094 | 1.60323 / 42.5 | element 2 |
| 4 | -1.696 | 0.301 | air |  |
| 5 | -0.563 | 0.112 | 1.7847 / 26.1 | element 3 |
| 6 | 2.273 | 0.026 | air |  |
| 7 | -2.098 | 0.073 | 1.80411 / 46.6 | element 4 |
| 8 | -0.647 | 0.004 | air |  |
| 9 | -17.482 | 0.087 | 1.732 / 51 | element 5 |
| 10 | -0.839 | 1.294753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.295 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 0.563 and taken as -0.563. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.

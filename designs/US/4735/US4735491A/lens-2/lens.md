# Endoscope objective, 4 elements, 1 mm

- lens: US4735491A/lens-2
- source: US4735491A
- example: Lens 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 4 elements with spherical surfaces only. The focal length is 1 mm, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2537 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7638 | 0.1396 | air |  |
| 3 | infinity | 1.9284 | 1.7859 / 44.18 |  |
| 4 | infinity | 2.1948 | 1.7859 / 44.18 | stop |
| 5 | infinity | 0.7232 | 1.7859 / 44.18 | element 2 |
| 6 | -2.3027 | 0.5836 | air |  |
| 7 | 2.0908 | 1.2687 | 1.6425 / 58.37 | element 3 |
| 8 | -1.5757 | 3.3747 | 1.78472 / 25.71 | element 4 |
| 9 | infinity | -0.050386 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.

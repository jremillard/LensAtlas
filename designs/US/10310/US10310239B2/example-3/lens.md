# Projection lens, 7 elements, 1 mm, f/2.34

- lens: US10310239B2/example-3
- source: US10310239B2
- example: Example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.34
- half_field_deg: 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.34, with a half field of 17.4
degrees

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.5624 | 0.206 | 1.804 / 46.58 | element 1 |
| 2 | -55.4302 | 0.5163 | air |  |
| 3 | 1.6761 | 0.1985 | 1.92287 / 18.9 | element 2 |
| 4 | 6.9088 | 0.0405 | air |  |
| 5 | infinity | 0.0824 | 1.804 / 46.58 | element 3 |
| 6 | 0.5592 | 0.7743 | air |  |
| 7 | infinity | 0.4501 | air | stop |
| 8 | -2.7458 | 0.1251 | 1.92287 / 18.9 | element 4 |
| 9 | 5.0818 | 0.0423 | air |  |
| 10 | -6.7441 | 0.3021 | 1.51633 / 64.14 | element 5 |
| 11 | -1.1212 | 0.0314 | air |  |
| 12 | 6.0229 | 0.3917 | 1.51633 / 64.14 | element 6 |
| 13 | -1.4497 | 0.0247 | air |  |
| 14 | 2.3799 | 0.2925 | 1.58913 / 61.13 | element 7 |
| 15 | -4.4021 | 0.2883 | air |  |
| 16 | infinity | 1.6064 | 1.63854 / 55.38 |  |
| 17 | infinity | 0.4487 | air |  |
| 18 | infinity | 0.0906 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.058 | air | to the image |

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
- The last thickness is 0.054 longer than the paraxial focus. Probably the screen is at a finite
  distance, which the patent does not print. The printed back focus is the paraxial one, for an
  object at infinity.

# Projection lens, 7 elements, 1 mm, f/2.4

- lens: US10310239B2/example-1
- source: US10310239B2
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.4, with a half field of 19.2
degrees

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.2638 | 0.2828 | 1.80401 / 46.59 | element 1 |
| 2 | -7.0229 | 0.6759 | air |  |
| 3 | 2.0057 | 0.2463 | 1.92287 / 18.9 | element 2 |
| 4 | infinity | 0.0356 | air |  |
| 5 | -5.3721 | 0.0912 | 1.83481 / 42.72 | element 3 |
| 6 | 0.6388 | 0.8173 | air |  |
| 7 | infinity | 0.5884 | air | stop |
| 8 | -6.6759 | 0.1633 | 1.92287 / 18.9 | element 4 |
| 9 | 5.7562 | 0.0337 | air |  |
| 10 | infinity | 0.3466 | 1.497 / 81.54 | element 5 |
| 11 | -1.2864 | 0.0456 | air |  |
| 12 | 7.5764 | 0.4086 | 1.497 / 81.54 | element 6 |
| 13 | -1.9242 | 0.0274 | air |  |
| 14 | 2.6849 | 0.3192 | 1.58913 / 61.13 | element 7 |
| 15 | -6.0855 | 0.3095 | air |  |
| 16 | infinity | 1.7787 | 1.63854 / 55.38 |  |
| 17 | infinity | 0.4968 | air |  |
| 18 | infinity | 0.1003 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.0656 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The last thickness is 0.053 longer than the paraxial focus. Probably the screen is at a finite
  distance, which the patent does not print. The printed back focus is the paraxial one, for an
  object at infinity.

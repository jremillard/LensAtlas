# Projection lens, 7 elements, 1 mm, f/2.4

- lens: US10310239B2/example-2
- source: US10310239B2
- example: Example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.4, with a half field of 19
degrees

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9059 | 0.2244 | 1.80401 / 46.59 | element 1 |
| 2 | infinity | 0.6778 | air |  |
| 3 | 2.035 | 0.2253 | 1.92287 / 18.9 | element 2 |
| 4 | infinity | 0.0352 | air |  |
| 5 | -17.7511 | 0.0901 | 1.83481 / 42.72 | element 3 |
| 6 | 0.6012 | 0.8617 | air |  |
| 7 | infinity | 0.5814 | air | stop |
| 8 | -3.8546 | 0.1451 | 1.92287 / 18.9 | element 4 |
| 9 | 5.3704 | 0.0334 | air |  |
| 10 | infinity | 0.3362 | 1.51633 / 64.14 | element 5 |
| 11 | -1.2817 | 0.0297 | air |  |
| 12 | 6.1834 | 0.3804 | 1.51633 / 64.14 | element 6 |
| 13 | -1.7579 | 0.0279 | air |  |
| 14 | 2.7697 | 0.3155 | 1.58913 / 61.13 | element 7 |
| 15 | -5.3382 | 0.3065 | air |  |
| 16 | infinity | 1.7577 | 1.63854 / 55.38 |  |
| 17 | infinity | 0.491 | air |  |
| 18 | infinity | 0.0992 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.064 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The last thickness is 0.053 longer than the paraxial focus. Probably the screen is at a finite
  distance, which the patent does not print. The printed back focus is the paraxial one, for an
  object at infinity.

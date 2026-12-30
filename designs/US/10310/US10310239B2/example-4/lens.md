# Projection lens, 7 elements, 1 mm, f/2.34

- lens: US10310239B2/example-4
- source: US10310239B2
- example: Example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.34
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/2.34, with a half field of 16.4
degrees

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6018 | 0.2062 | 1.7725 / 49.6 | element 1 |
| 2 | -13.174 | 0.0077 | air |  |
| 3 | 1.454 | 0.1766 | 1.92287 / 18.9 | element 2 |
| 4 | 3.0253 | 0.0691 | air |  |
| 5 | infinity | 0.0768 | 1.755 / 52.32 | element 3 |
| 6 | 0.4997 | 0.5739 | air |  |
| 7 | infinity | 0.422 | air | stop |
| 8 | -2.2416 | 0.1152 | 1.92287 / 18.9 | element 4 |
| 9 | 5.1883 | 0.0461 | air |  |
| 10 | -5.7942 | 0.2757 | 1.51633 / 64.14 | element 5 |
| 11 | -0.9959 | 0.027 | air |  |
| 12 | 6.3667 | 0.3609 | 1.51633 / 64.14 | element 6 |
| 13 | -1.2076 | 0.0077 | air |  |
| 14 | 2.3721 | 0.2459 | 1.58913 / 61.13 | element 7 |
| 15 | -4.9746 | 0.2687 | air |  |
| 16 | infinity | 1.4972 | 1.63854 / 55.38 |  |
| 17 | infinity | 0.4182 | air |  |
| 18 | infinity | 0.0845 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.055 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The last thickness is 0.055 longer than the paraxial focus. Probably the screen is at a finite
  distance, which the patent does not print. The patent prints 0.47 for the
  back focus, the calculated one is 1.657; the other examples agree, so this is probably a misprint.

# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-1
- source: US4907868A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.8
- half_field_deg: 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system for deflecting image". It
has 12 elements with spherical surfaces only. The focal length is 300 mm at f/2.8, with a half field
of 4.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.125 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.55 | 19.44 | 1.43387 / 95.1 | element 1 |
| 2 | -334.36 | 1.23 | air |  |
| 3 | 110.16 | 17.91 | 1.497 / 81.6 | element 2 |
| 4 | -280.81 | 0.43 | air |  |
| 5 | -258.76 | 5.63 | 1.8061 / 40.9 | element 3 |
| 6 | 373.36 | 17.98 | air |  |
| 7 | 53.56 | 6.14 | 1.58913 / 61 | element 4 |
| 8 | 44.62 | 22.54 | air |  |
| 9 | -200.53 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -73.08 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 94.71 | 31.38 | air |  |
| 12 | 867.04 | 5.93 | 1.69895 / 30.1 | element 7 |
| 13 | -79.27 | 2.56 | 1.8061 / 40.9 | element 8 |
| 14 | 217.33 | 11.46 | air |  |
| 15 | 58.7 | 5.83 | 1.618 / 63.4 | element 9 |
| 16 | 399.79 | 13.25 | air |  |
| 17 | -161.69 | 1.84 | 1.5927 / 35.3 | element 10 |
| 18 | 63.64 | 21.65 | air |  |
| 19 | 325.29 | 5.12 | 1.60729 / 59.4 | element 11 |
| 20 | -151.28 | 7.34 | air |  |
| 21 | 145.64 | 5.12 | 1.618 / 63.4 | element 12 |
| 22 | -503.84 | 101.908083 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

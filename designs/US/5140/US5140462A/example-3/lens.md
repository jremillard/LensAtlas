# Telephoto lens, 15 elements, 300 mm, f/2.8

- lens: US5140462A/example-3
- source: US5140462A
- example: Example 3, in text.md
- type: telephoto lens
- elements: 15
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

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system having image deflecting
function". It has 15 elements with spherical surfaces only. The focal length is 300 mm at f/2.8,
with a half field of 4.12 degrees.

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
| 1 | 101.64 | 19.43 | 1.43387 / 95.1 | element 1 |
| 2 | -509.25 | 1.23 | air |  |
| 3 | 91.48 | 19.13 | 1.497 / 81.6 | element 2 |
| 4 | -261.73 | 0.05 | air |  |
| 5 | -261.27 | 5.63 | 1.7725 / 49.6 | element 3 |
| 6 | 289.64 | 0.51 | air |  |
| 7 | 56.21 | 6.14 | 1.56873 / 63.1 | element 4 |
| 8 | 44.83 | 45.4 | air |  |
| 9 | -217.18 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -67.33 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 73.09 | 31.68 | air |  |
| 12 | -705.27 | 5.83 | 1.62374 / 47.1 | element 7 |
| 13 | -54.07 | 1.84 | 1.804 / 46.6 | element 8 |
| 14 | 453.26 | 1.53 | air |  |
| 15 | infinity | 1.02 | 1.51633 / 64.1 | element 9 |
| 16 | 86.943 | 0.01 | 1.4059 / 52.8 | element 10 |
| 17 | 86.943 | 3.58 | 1.51633 / 64.1 | element 11 |
| 18 | infinity | 2.35 | air |  |
| 19 | 172.81 | 4.3 | 1.497 / 81.6 | element 12 |
| 20 | -91.97 | 1.53 | air |  |
| 21 | -51.59 | 2.05 | 1.92286 / 20.9 | element 13 |
| 22 | -685.33 | 17.07 | air |  |
| 23 | -218.21 | 5.11 | 1.72342 / 38 | element 14 |
| 24 | -57.44 | 0.1 | air |  |
| 25 | 242.37 | 5.83 | 1.80518 / 25.4 | element 15 |
| 26 | -316.54 | 117.562914 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

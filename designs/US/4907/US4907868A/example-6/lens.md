# Telephoto lens, 12 elements, 300 mm, f/2.8

- lens: US4907868A/example-6
- source: US4907868A
- example: Example 6, in text.md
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
| 1 | 103.85 | 19.43 | 1.43387 / 95.1 | element 1 |
| 2 | -460.24 | 1.23 | air |  |
| 3 | 97.53 | 17.9 | 1.497 / 81.6 | element 2 |
| 4 | -290.78 | 0.81 | air |  |
| 5 | -269.14 | 5.63 | 1.8061 / 40.9 | element 3 |
| 6 | 387.47 | 10.6 | air |  |
| 7 | 50.65 | 6.14 | 1.58913 / 61 | element 4 |
| 8 | 41.76 | 24.02 | air |  |
| 9 | -263.32 | 6.14 | 1.80518 / 25.4 | element 5 |
| 10 | -75.11 | 2.56 | 1.6134 / 43.8 | element 6 |
| 11 | 81.66 | 29.72 | air |  |
| 12 | 320.07 | 6.14 | 1.58921 / 41.1 | element 7 |
| 13 | -61.63 | 2.05 | 1.816 / 46.6 | element 8 |
| 14 | 177.28 | 11.07 | air |  |
| 15 | 181.99 | 3.58 | 1.497 / 81.6 | element 9 |
| 16 | -196 | 4.87 | air |  |
| 17 | -45.99 | 1.84 | 1.76182 / 26.5 | element 10 |
| 18 | -252.61 | 10.09 | air |  |
| 19 | -133.98 | 5.11 | 1.7859 / 44.2 | element 11 |
| 20 | -52.13 | 0.1 | air |  |
| 21 | 257.84 | 4.09 | 1.5927 / 35.3 | element 12 |
| 22 | -176.36 | 124.895876 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.

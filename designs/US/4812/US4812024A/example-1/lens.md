# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9

- lens: US4812024A/example-1
- source: US4812024A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.4 to 1.9
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.4 to 1.9, with a half field of 23.8 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 23.8 | 0.1334 | 2.2631 | 0.2014 | 0.756386 |
| 2 | 5.6 | 1.9 | not given | 2.1555 | 0.306 | 0.1364 | 0.757538 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.756 | 0.134 | 1.80518 / 25.4 | element 1 |
| 2 | 3.442 | 0.591 | 1.51633 / 64.1 | element 2 |
| 3 | -9.531 | 0.016 | air |  |
| 4 | 2.763 | 0.386 | 1.60311 / 60.7 | element 3 |
| 5 | 11.218 | d5 | air |  |
| 6 | 14.307 | 0.086 | 1.713 / 53.8 | element 4 |
| 7 | 1.215 | 0.312 | air |  |
| 8 | -1.631 | 0.086 | 1.713 / 53.8 | element 5 |
| 9 | 1.631 | 0.257 | 1.84666 / 23.9 | element 6 |
| 10 | -82.069 | d10 | air |  |
| 11 | -2.373 | 0.096 | 1.713 / 53.8 | element 7 |
| 12 | -14.802 | d12 | air |  |
| 13 | 12.778 | 0.419 | 1.6968 / 55.5 | element 8 |
| 14 | -2.092 | 0.107 | air |  |
| 15 | infinity | 0.214 | air | stop |
| 16 | 3.733 | 0.333 | 1.65844 / 50.9 | element 9 |
| 17 | -7.603 | 0.144 | air |  |
| 18 | -2.384 | 0.107 | 1.80518 / 25.4 | element 10 |
| 19 | -13.781 | 0.016 | air |  |
| 20 | 3.216 | 0.236 | 1.65844 / 50.9 | element 11 |
| 21 | 26.338 | 1.719 | air |  |
| 22 | 9.547 | 0.086 | 1.80518 / 25.4 | element 12 |
| 23 | 1.909 | 0.065 | air |  |
| 24 | 3.035 | 0.333 | 1.56384 / 60.7 | element 13 |
| 25 | -3.035 | 0.016 | air |  |
| 26 | 2.109 | 0.3 | 1.51742 / 52.4 | element 14 |
| 27 | -11.863 | 0.429 | air |  |
| 28 | infinity | 0.591 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

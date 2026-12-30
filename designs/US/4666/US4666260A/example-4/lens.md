# Telephoto lens, 10 elements, 200 mm, f/4

- lens: US4666260A/example-4
- source: US4666260A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto macro lens
system". It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a
half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.422 | 5.7 | 1.48749 / 70.1 | element 1 |
| 2 | 1429.49 | 0.5 | air |  |
| 3 | 56.341 | 9.02 | 1.497 / 81.6 | element 2 |
| 4 | 854.349 | 0.5 | air |  |
| 5 | 51.589 | 6.56 | 1.497 / 81.6 | element 3 |
| 6 | 109.922 | 3.07 | air |  |
| 7 | 283.128 | 7 | 1.6134 / 43.8 | element 4 |
| 8 | 32.879 | 10 | air |  |
| 9 | -117.511 | 2.5 | 1.63636 / 35.4 | element 5 |
| 10 | 136.356 | 7.63 | 1.6968 / 55.5 | element 6 |
| 11 | -202.731 | 0.2 | air |  |
| 12 | 99.389 | 3.57 | 1.7725 / 49.7 | element 7 |
| 13 | 756.104 | 7.31 | air |  |
| 14 | -230.002 | 2.66 | 1.80518 / 25.4 | element 8 |
| 15 | -70.366 | 0.1 | air |  |
| 16 | -81.76 | 4.59 | 1.7725 / 49.7 | element 9 |
| 17 | 51.723 | 49.94 | air |  |
| 18 | 78.773 | 5 | 1.51633 / 64.1 | element 10 |
| 19 | -330.88 | 61.031148 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 61 | mm | 0.244 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13, 17 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.

# Telephoto lens, 12 elements, 300 mm, f/4.5

- lens: US5121978A/example-1
- source: US5121978A
- example: Example 1, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 4.5
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image blur compensating
telephotographic lens". It has 12 elements with spherical surfaces only. The focal length is 300 mm
at f/4.5, with a half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.285 | 12.67 | 1.43387 / 95.2 | element 1 |
| 2 | -300.841 | 0.3 | air |  |
| 3 | 77.245 | 9.41 | 1.497 / 81.6 | element 2 |
| 4 | 1174.462 | 1.6 | air |  |
| 5 | -515.938 | 3.7 | 1.72047 / 34.7 | element 3 |
| 6 | 154.16 | 40 | air |  |
| 7 | 218.479 | 6.3 | 1.80518 / 25.4 | element 4 |
| 8 | -67.389 | 3.5 | 1.6779 / 50.7 | element 5 |
| 9 | 51.474 | 6.17 | air |  |
| 10 | -119.627 | 2.4 | 1.7725 / 49.6 | element 6 |
| 11 | 106.859 | 6 | air |  |
| 12 | 161.676 | 5.3 | 1.51633 / 64.1 | element 7 |
| 13 | -92.658 | 0.1 | air |  |
| 14 | 59.518 | 8 | 1.51454 / 54.7 | element 8 |
| 15 | -48.475 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | -133.104 | 8.23 | air |  |
| 17 | 788.061 | 3.8 | 1.51633 / 64.1 | element 10 |
| 18 | -76.596 | 7.32 | air |  |
| 19 | -68.399 | 2.1 | 1.757 / 47.9 | element 11 |
| 20 | 68.857 | 18.25 | air |  |
| 21 | 77.137 | 3.4 | 1.80518 / 25.4 | element 12 |
| 22 | 204.62 | 89.280335 | air | to the image |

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

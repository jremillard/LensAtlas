# Projection lens, 12 elements, 33.173 mm, f/1.7

- lens: US6633436B2/embodiment-9
- source: US6633436B2
- example: Embodiment 9, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.173
- f_number: 1.7
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Optical system, projection optical
system, image projection apparatus having it, and image pickup apparatus". It has 12 elements with
spherical surfaces only. The focal length is 33.173 mm at f/1.7, with a half field of 25.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.349 | 5.31 | 1.62299 / 58.2 | element 1 |
| 2 | -261.785 | 0.19 | air |  |
| 3 | 77.542 | 2.2 | 1.60311 / 60.6 | element 2 |
| 4 | 27.887 | 10.8 | air |  |
| 5 | -52.176 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 68.068 | 6.19 | air |  |
| 7 | 118.172 | 2.49 | 1.834 / 37.2 | element 4 |
| 8 | -3983.315 | 12.03 | air |  |
| 9 | 92.714 | 3.9 | 1.834 / 37.2 | element 5 |
| 10 | -70.519 | 1.01 | air |  |
| 11 | -43.867 | 1.3 | 1.74077 / 27.8 | element 6 |
| 12 | -338.058 | 4.4 | air |  |
| 13 | 45.47 | 4.97 | 1.713 / 53.9 | element 7 |
| 14 | -96.933 | 4.53 | air |  |
| 15 | infinity | 4.96 | air | stop |
| 16 | 54.871 | 1.1 | 1.51823 / 58.9 | element 8 |
| 17 | 23.723 | 11.67 | air |  |
| 18 | -18.008 | 1.5 | 1.76182 / 26.5 | element 9 |
| 19 | 124.892 | 8.4 | 1.51633 / 64.1 | element 10 |
| 20 | -24.775 | 0.19 | air |  |
| 21 | -162.271 | 5.63 | 1.6968 / 55.5 | element 11 |
| 22 | -37.421 | 0.89 | air |  |
| 23 | 62.739 | 6.63 | 1.7859 / 44.2 | element 12 |
| 24 | -217.192 | 15 | air |  |
| 25 | infinity | 32 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.61342 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.17296 | mm | 0.133 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 12, 15, 17, 22 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.

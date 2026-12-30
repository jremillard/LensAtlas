# Telephoto lens, 6 elements, 68.02 mm, f/2.5

- lens: US7542219B2/embodiment-4
- source: US7542219B2
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.02
- f_number: 2.5
- half_field_deg: 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Hoya Corporation from the patent "Intermediate telephoto lens system". It has 6
elements with spherical surfaces only. The focal length is 68.02 mm at f/2.5, with a half field of
6.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.96 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.73 | 4.49 | 1.6968 / 55.5 | element 1 |
| 2 | 148 | 0.1 | air |  |
| 3 | 19.823 | 3.98 | 1.72916 / 54.7 | element 2 |
| 4 | 33.912 | 3.81 | air |  |
| 5 | 40.674 | 1.2 | 1.78472 / 25.7 | element 3 |
| 6 | 13.418 | 7.65 | air |  |
| 7 | -27.534 | 1 | 1.69895 / 30.1 | element 4 |
| 8 | -141.5 | 1.98 | 1.51633 / 64.1 | element 5 |
| 9 | -47.175 | 3.85 | air |  |
| 10 | 129.576 | 2.39 | 1.7552 / 27.5 | element 6 |
| 11 | -49.7 | 37.965699 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.02 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.97 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

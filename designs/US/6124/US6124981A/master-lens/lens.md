# Telephoto lens, 8 elements, 293.27 mm, f/2.93

- lens: US6124981A/master-lens
- source: US6124981A
- example: Numerical Embodiment of Master Lens, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.27
- f_number: 2.93
- half_field_deg: 4.22
- wavelength_um: 0.5876
- reading: program

## Description

The master lens (a telephoto lens) by Canon Kabushiki Kaisha from the patent "Attachment lens having diffraction
surface". It has 8 elements with spherical surfaces only. The focal length is 293.27 mm at f/2.93,
with a half field of 4.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.22 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.51633 / 64.2 |  |
| 2 | infinity | 1 | air |  |
| 3 | 131.303 | 15.5 | 1.43387 / 95.1 | element 1 |
| 4 | -472.659 | 0.69 | air |  |
| 5 | 109.103 | 18.23 | 1.497 / 81.6 | element 2 |
| 6 | -450.65 | 3.45 | air |  |
| 7 | -345.086 | 5.55 | 1.72047 / 34.7 | element 3 |
| 8 | 274.876 | 31.3 | air |  |
| 9 | 47.161 | 6.1 | 1.58913 / 61.2 | element 4 |
| 10 | 41.324 | 17.08 | air |  |
| 11 | -214.529 | 6 | 1.80518 / 25.4 | element 5 |
| 12 | -72.608 | 2.5 | 1.6134 / 43.8 | element 6 |
| 13 | 84.898 | 33.2 | air |  |
| 14 | 172.436 | 2.5 | 1.6968 / 55.5 | element 7 |
| 15 | 55.38 | 8 | 1.618 / 63.4 | element 8 |
| 16 | -280.316 | 3 | air |  |
| 17 | infinity | 33.5 | air | stop |
| 18 | infinity | 2 | 1.51633 / 64.2 |  |
| 19 | infinity | 77.409293 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.27 | mm | 1.17 | printed | Numerical Embodiment of Master Lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

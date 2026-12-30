# Telephoto lens, 16 elements, 294.17 mm, f/2.9

- lens: US6115188A/example-2
- source: US6115188A
- example: Example 2, in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294.17
- f_number: 2.9
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 16 elements with spherical surfaces only. The focal length is 294.17 mm at
f/2.9, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.473 | 17 | 1.43387 / 95.1 | element 1 |
| 2 | -307.517 | 10.73 | air |  |
| 3 | 99.685 | 11.3 | 1.496999 / 81.6 | element 2 |
| 4 | 643.99 | 5.85 | air |  |
| 5 | -304.401 | 4.5 | 1.772499 / 49.6 | element 3 |
| 6 | 121.012 | 0.15 | air |  |
| 7 | 83.253 | 14 | 1.496999 / 81.6 | element 4 |
| 8 | -619.135 | 0.15 | air |  |
| 9 | 52.533 | 5.8 | 1.60342 / 38 | element 5 |
| 10 | 42.498 | 32.7 | air |  |
| 11 | 1185.504 | 3.76 | 1.846659 / 23.8 | element 6 |
| 12 | -164.476 | 0 | air |  |
| 13 | -164.476 | 2.2 | 1.834807 / 42.7 | element 7 |
| 14 | 98.692 | 47.87 | air |  |
| 15 | infinity | 6.05 | air | stop |
| 16 | 70.883 | 1.8 | 1.846659 / 23.8 | element 8 |
| 17 | 29.52 | 8.4 | 1.785896 / 44.2 | element 9 |
| 18 | -767.243 | 0.95 | air |  |
| 19 | 78.009 | 4.87 | 1.846659 / 23.8 | element 10 |
| 20 | -87.548 | 1.65 | 1.696797 / 55.5 | element 11 |
| 21 | 33.742 | 4.84 | air |  |
| 22 | -85.087 | 1.6 | 1.834807 / 42.7 | element 12 |
| 23 | 59.332 | 2.16 | air |  |
| 24 | 97.295 | 8 | 1.749497 / 35.3 | element 13 |
| 25 | -38.518 | 1.8 | 1.805181 / 25.4 | element 14 |
| 26 | -182.752 | 0.15 | air |  |
| 27 | 53.888 | 5.4 | 1.51633 / 64.2 | element 15 |
| 28 | -1394.217 | 10 | air |  |
| 29 | infinity | 2 | 1.51633 / 64.2 | element 16 |
| 30 | infinity | 53.973193 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.17 | mm | 1.18 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the radius -1394.217 of surface 28 again for the two faces of the
  filter behind it (surfaces 29 and 30). All other examples have a plane filter there, so both faces
  are taken as plane.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

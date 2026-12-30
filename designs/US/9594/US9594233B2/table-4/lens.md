# Zoom lens, 5 elements, 21.353 to 24.138 mm, f/2.409 to 2.558

- lens: US9594233B2/table-4
- source: US9594233B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.353 to 24.138
- f_number: 2.409 to 2.558
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Coretronic Corporation from the patent "Zoom lens". It has 5 elements. The focal
length is 21.353 to 24.138 mm at f/2.409 to 2.558. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d10 |
|---|---|---|---|---|
| 1 | 21.353 | 2.409 | 40.154 | 21.56366 |
| 2 | 24.138 | 2.558 | 32.95 | 23.14876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.8 | 1.516 / 64.14 | element 1 |
| 2 | 24.9 | d2 | air |  |
| 3 | 50.1 | 4.8 | 1.603 / 60.64 | element 2 |
| 4 | -50.1 | 0.93 | air |  |
| 5 | 17.7 | 10.18 | 1.667 / 48.33 | element 3 |
| 6 | 92.5 | 1.13 | air |  |
| 7 | -40.9 | 3.03 | 1.785 / 25.68 | element 4 |
| 8 | 14.6 | 1.07 | air |  |
| 9 | 98.9 | 5.77 | 1.639 / 55.38 | element 5 |
| 10 | -17.7 | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.353 | mm | 0.0854 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.138 | mm | 0.0966 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: on surface S7.
- The patent prints 19.934 and 21.659 mm for the distance D2 from the last lens to the image unit.
  The calculated foci lie 1.5 to 1.7 mm behind it, and the focal lengths come out up to 0.35 % too
  short. A number of the table seems to be misprinted; it was not found. The calculated foci are
  used here.

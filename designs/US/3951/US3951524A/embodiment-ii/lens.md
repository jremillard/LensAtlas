# Projection lens, 5 elements, 1 mm, f/1.3

- lens: US3951524A/embodiment-ii
- source: US3951524A
- example: Embodiment II, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for motion
picture projector". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/1.3, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.92337 | 0.1542 | 1.744 / 44.9 | element 1 |
| 2 | 8.12744 | 0.2168 | air |  |
| 3 | -0.89815 | 0.48 | 1.76182 / 26.5 | element 2 |
| 4 | 1.00826 | 0.01579 | air |  |
| 5 | 1.26821 | 0.20316 | 1.744 / 44.9 | element 3 |
| 6 | -0.816 | 0.01158 | air |  |
| 7 | 0.682631 | 0.40842 | 1.6968 / 55.6 | element 4 |
| 8 | 1.56179 | 0.07526 | air |  |
| 9 | -1.58529 | 0.05579 | 1.68893 / 31.1 | element 5 |
| 10 | 2.14157 | 0.290902 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint corrected: the radius of surface 3 is printed as 0.89815 and taken as -0.89815. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

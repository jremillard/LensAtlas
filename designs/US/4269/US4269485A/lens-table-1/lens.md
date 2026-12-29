# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4269485A/lens-table-1
- source: US4269485A
- example: Lens table 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 30.71
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Method for focusing an
objective lens of endoscope". It has 6 elements with spherical surfaces only. The focal length is 1
mm at f/3, with a half field of 30.71 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3 | 30.708333 | infinity | 0.34 | -0.000403 |
| 2 | not given | 3 | not given | 1.276 | 1.888 | 0.000892 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.063 | 0.426 | 1.6968 / 55.5 | element 1 |
| 2 | -0.6843 | 0.128 | 1.78472 / 25.7 | element 2 |
| 3 | 2.2051 | 0.085 | air |  |
| 4 | 1.9243 | 0.128 | 1.78472 / 25.7 | element 3 |
| 5 | 0.4255 | 0.426 | 1.6968 / 55.5 | element 4 |
| 6 | -0.8834 | d6 | air |  |
| 7 | infinity | 0.213 | 1.51633 / 64.2 | element 5 |
| 8 | -2.1277 | 0.043 | air |  |
| 9 | 2.1277 | 0.213 | 1.51633 / 64.2 | element 6 |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The second position is the end of the focusing range. The patent does not print its object
  distance; the one given puts the image on the last surface, where the fiber bundle touches.

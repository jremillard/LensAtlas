# Converter lens, 7 elements, -100 mm, f/2.8

- lens: US4239340A/embodiment-3
- source: US4239340A
- example: Embodiment 3, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Minolta Camera Kabushiki Kaisha from the patent "Conversion lens system". It has
7 elements with spherical surfaces only. The focal length is -100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.227 | 1.493 | 1.7425 / 52.5 | element 1 |
| 2 | 17.578 | 3.56 | air |  |
| 3 | 41.296 | 6.087 | 1.5927 / 35.3 | element 2 |
| 4 | -53.113 | 1.493 | 1.7725 / 49.8 | element 3 |
| 5 | 18.619 | 11.551 | 1.5814 / 40.3 | element 4 |
| 6 | -25.868 | 1.149 | air |  |
| 7 | -29.543 | 1.493 | 1.744 / 44.9 | element 5 |
| 8 | -780.34 | 8.494 | air |  |
| 9 | -83.436 | 10.566 | 1.5111 / 60.6 | element 6 |
| 10 | -22.31 | 0.172 | air |  |
| 11 | -82.122 | 1.723 | 1.8074 / 31.6 | element 7 |
| 12 | 412.76 | -154.26481 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The conversion lens multiplies the focal length of the original objective by 2.0.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the patent calls 2.8 the effective F-number, that of the original objective with this
  conversion lens behind it.

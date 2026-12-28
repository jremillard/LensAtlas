# Telephoto lens, 16 elements, 294 mm, f/4.14

- lens: US7643228B2/embodiment-3
- source: US7643228B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 16 elements with spherical surfaces only. The focal length is 294
mm at f/4.14, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.586 / 58.6 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 118.585 | 9.49 | 1.7581 / 51 | element 1 |
| 4 | -282.888 | 0.39 | 1.7088 / 21.63 | element 2 |
| 5 | -245.58 | 0.05 | 1.5963 / 13.86 | element 3 |
| 6 | -304.535 | 0.15 | air |  |
| 7 | 111.528 | 6.25 | 1.487 / 70.4 | element 4 |
| 8 | 790.662 | 5.08 | air |  |
| 9 | -257.29 | 3.4 | 1.8571 / 25.3 | element 5 |
| 10 | 198.501 | 0.15 | air |  |
| 11 | 51.772 | 7.14 | 1.4872 / 70.3 | element 6 |
| 12 | 122.949 | 8.63 | air |  |
| 13 | 48.864 | 3 | 1.6224 / 60.1 | element 7 |
| 14 | 34.346 | 10.96 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | infinity | 4 | air |  |
| 17 | 165.105 | 3.24 | 1.7308 / 26.9 | element 8 |
| 18 | -171.1 | 2 | 1.885 / 41 | element 9 |
| 19 | 81.708 | 33.04 | air |  |
| 20 | 103.672 | 1.6 | 1.85 / 23 | element 10 |
| 21 | 27.632 | 6.69 | 1.624 / 36 | element 11 |
| 22 | -55.631 | 0.75 | air |  |
| 23 | infinity | 0 | air |  |
| 24 | 73.585 | 4.11 | 1.861 / 26.8 | element 12 |
| 25 | -50.59 | 1.5 | 1.78 / 50 | element 13 |
| 26 | 25.3 | 5.81 | air |  |
| 27 | -27.223 | 1.5 | 1.78 / 50 | element 14 |
| 28 | -56.849 | 2.74 | air |  |
| 29 | 46.248 | 7 | 1.5348 / 49.2 | element 15 |
| 30 | -30.195 | 2.38 | 1.885 / 41 | element 16 |
| 31 | -70.012 | 65.526118 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

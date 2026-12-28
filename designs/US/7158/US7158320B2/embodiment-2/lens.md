# Wide-angle lens, 11 elements, 20.5 mm, f/2.86

- lens: US7158320B2/embodiment-2
- source: US7158320B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 2.86
- half_field_deg: 46.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 11 elements with spherical surfaces only. The focal length is
20.5 mm at f/2.86, with a half field of 46.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.585 | 2 | 1.58913 / 61.2 | element 1 |
| 2 | 20.744 | 6.87 | air |  |
| 3 | 54.273 | 2 | 1.559625 / 61.2 | element 2 |
| 4 | 23.026 | 6.05 | air |  |
| 5 | 87.546 | 9.03 | 1.58913 / 61.2 | element 3 |
| 6 | -62.508 | 1.5 | air |  |
| 7 | 22.69 | 1.05 | 1.772499 / 49.6 | element 4 |
| 8 | 10.276 | 3.86 | air |  |
| 9 | 46.75 | 7.14 | 1.805177 / 25.4 | element 5 |
| 10 | -1963.864 | 0.1 | air |  |
| 11 | 59.12 | 9.06 | 1.51633 / 64.2 | element 6 |
| 12 | -15.275 | 0.5 | air |  |
| 13 | infinity | 5.6 | air | stop |
| 14 | -27.617 | 1.9 | 1.6727 / 32.1 | element 7 |
| 15 | 31.694 | 0.8 | air |  |
| 16 | -204.218 | 1.7 | 1.805177 / 25.4 | element 8 |
| 17 | -67.77 | 0.1 | 1.72934 / 11.51 | element 9 |
| 18 | -296.207 | 3.3 | 1.48749 / 70.2 | element 10 |
| 19 | -16.237 | 0.1 | air |  |
| 20 | -127.852 | 3.06 | 1.772499 / 49.6 | element 11 |
| 21 | -33.513 | 35.380183 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

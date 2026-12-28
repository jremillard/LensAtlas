# Camera lens, 12 elements, 24.48 mm, f/2.86

- lens: US7643228B2/embodiment-15
- source: US7643228B2
- example: Numerical Embodiment 15, TABLE-US-00021 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 2.86
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 12 elements with spherical surfaces only. The focal length is
24.48 mm at f/2.86, with a half field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.998 | 3.78 | 1.5959 / 61.6 | element 1 |
| 2 | 300.555 | 0.15 | air |  |
| 3 | 44.538 | 1 | 1.885 / 41 | element 2 |
| 4 | 16.752 | 6.89 | air |  |
| 5 | 18.821 | 2.85 | 1.85 / 23 | element 3 |
| 6 | 28.023 | 4.09 | air |  |
| 7 | 22.808 | 0.9 | 1.8628 / 27.5 | element 4 |
| 8 | 11.104 | 2.76 | air |  |
| 9 | 65.695 | 1.98 | 1.8551 / 24.6 | element 5 |
| 10 | -74.883 | 0.25 | air |  |
| 11 | -102.304 | 7.35 | 1.5283 / 66.3 | element 6 |
| 12 | 52.34 | 3.42 | air |  |
| 13 | infinity | 0.15 | air | stop |
| 14 | 37.044 | 4.55 | 1.8313 / 38.1 | element 7 |
| 15 | -20.625 | 2.34 | air |  |
| 16 | -21.355 | 5.02 | 1.85 / 23 | element 8 |
| 17 | 30.815 | 0.1 | 1.5963 / 13.9 | element 9 |
| 18 | 27.846 | 0.3 | 1.7088 / 21.6 | element 10 |
| 19 | 39.99 | 1.18 | air |  |
| 20 | -56.73 | 2.18 | 1.487 / 70.4 | element 11 |
| 21 | -17.915 | 0.15 | air |  |
| 22 | 10923.846 | 2.6 | 1.7375 / 52 | element 12 |
| 23 | -26.864 | 38.000993 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0979 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

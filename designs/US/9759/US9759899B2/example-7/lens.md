# Camera lens, 17 elements, 8.201 mm, f/1.26

- lens: US9759899B2/example-7
- source: US9759899B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.201
- f_number: 1.26
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.201 mm at f/1.26, with a half field of
28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.3211 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 43.98071 | 8.5108 | 1.595 / 67.73 | element 2 |
| 3 | -389.31854 | 0.01 | air |  |
| 4 | 41.66598 | 5.4731 | 1.497 / 81.61 | element 3 |
| 5 | 127.23023 | 0.862 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.75969 | 4.0819 | air |  |
| 8 | -60.61502 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 19.35559 | 3.9124 | 2.104 / 17.02 | element 6 |
| 10 | 767.72616 | 0.9366 | air |  |
| 11 | -55.57829 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | -250.01682 | 32.467 | air |  |
| 13 | -24.80621 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 49.01706 | 1.4963 | 2.003 / 19.32 | element 9 |
| 15 | 103.04484 | 6.068 | air |  |
| 16 | -95.30152 | 3.0036 | 1.9 / 37.37 | element 10 |
| 17 | -23.1018 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 25.00011 | 2.7793 | 1.497 / 81.61 | element 11 |
| 20 | 89.6048 | 0.1 | air |  |
| 21 | 19.09114 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -64.85477 | 0.9693 | air |  |
| 23 | -25.70044 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 116.22974 | 7.5 | air |  |
| 25 | -103.00875 | 2.9518 | 2.003 / 19.32 | element 14 |
| 26 | -22.96866 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88894 | 2.5 | air |  |
| 29 | 42.31783 | 2.4998 | 1.697 / 55.53 | element 16 |
| 30 | -42.31783 | 0.1 | air |  |
| 31 | 18.25064 | 2.4895 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 10.02611 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.201 | mm | 0.0328 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.

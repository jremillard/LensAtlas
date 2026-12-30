# Zoom lens, 12 elements, 38.8 to 75.68 mm, f/4.3 to 6.9

- lens: US5666229A/embodiment-21
- source: US5666229A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.8 to 75.68
- f_number: 4.3 to 6.9
- half_field_deg: 29.6 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements with spherical surfaces only. The focal length is 38.8 to 75.68 mm at f/4.3 to 6.9, with a
half field of 29.6 to 15.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8 | 4.3 | 29.6 | 2.1349 | 4.7612 | 3.1959 | 15.1723 | 9.535807 |
| 2 | 75.68 | 6.9 | 15.7 | 10.393 | 3.5057 | 4.4513 | 6.4633 | 33.752204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -136.6894 | 1.5 | 1.80384 / 33.89 | element 1 |
| 2 | 39.0402 | 3.51 | 1.56384 / 60.69 | element 2 |
| 3 | -80.2574 | 0.13 | air |  |
| 4 | 42.4571 | 3.01 | 1.6228 / 57.03 | element 3 |
| 5 | -147.2072 | d5 | air |  |
| 6 | -32.7823 | 1.26 | 1.77279 / 49.45 | element 4 |
| 7 | 28.5446 | 1 | air |  |
| 8 | 18.8958 | 2.76 | 1.78472 / 25.8 | element 5 |
| 9 | -251.4186 | 1 | air |  |
| 10 | -26.8968 | 1.26 | 1.79668 / 45.37 | element 6 |
| 11 | 129.1609 | d11 | air |  |
| 12 | 360.3996 | 1.88 | 1.53996 / 59.6 | element 7 |
| 13 | -21.5975 | d13 | air |  |
| 14 | infinity | 1.51 | air | stop |
| 15 | 21.9826 | 3.27 | 1.53996 / 59.6 | element 8 |
| 16 | -13.3086 | 1.26 | 1.80518 / 25.35 | element 9 |
| 17 | -36.5419 | d17 | air |  |
| 18 | -71.7851 | 2.89 | 1.80518 / 25.35 | element 10 |
| 19 | -20.7264 | 0.38 | air |  |
| 20 | -37.6538 | 1.26 | 1.84042 / 45.35 | element 11 |
| 21 | -504.2084 | 4.4 | air |  |
| 22 | -12.4513 | 1.51 | 1.77279 / 49.45 | element 12 |
| 23 | -53.6689 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 75.68 | mm | 0.303 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 13 is printed as -20.5975 and taken as -21.5975. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.

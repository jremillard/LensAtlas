# Zoom lens, 12 elements, 12 to 29 mm, f/1.2 to 1.4

- lens: US4818083A/embodiment-9
- source: US4818083A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 12 to 29
- f_number: 1.2 to 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 12
elements with spherical surfaces only. The focal length is 12 to 29 mm at f/1.2 to 1.4. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 34.097 | 18.71 | 4.62 | 1.324742 |
| 2 | 29 | 1.4 | not given | 20.175 | 14.922 | 16.296 | 7.034 | 1.6512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.1071 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 58.7963 | 10.3 | 1.60311 / 60.7 | element 2 |
| 3 | -182.7541 | 0.15 | air |  |
| 4 | 42.7525 | 6.7 | 1.6968 / 55.52 | element 3 |
| 5 | 116.4808 | d5 | air |  |
| 6 | 79.8595 | 1 | 1.834 / 37.16 | element 4 |
| 7 | 16.8977 | 6.5 | air |  |
| 8 | -21.0692 | 1 | 1.6779 / 55.33 | element 5 |
| 9 | 37.9713 | 3.8 | 1.84666 / 23.78 | element 6 |
| 10 | -85.4768 | d10 | air |  |
| 11 | 93.5629 | 3.4 | 1.834 / 37.16 | element 7 |
| 12 | -58.2455 | 0.15 | air |  |
| 13 | 42.6717 | 2.5 | 1.834 / 37.16 | element 8 |
| 14 | 263.3215 | 2 | air |  |
| 15 | -47.098 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 89.1812 | 1.8 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 218.8046 | 3.8 | 1.7725 / 49.66 | element 10 |
| 19 | -37.4666 | 0.15 | air |  |
| 20 | 28.8015 | 6.6 | 1.6968 / 55.52 | element 11 |
| 21 | -27.3008 | 1.2 | 1.84666 / 223.78 | element 12 |
| 22 | 144.0063 | d22 | air |  |
| 23 | infinity | 14 | 1.51633 / 64.15 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 6 | 1.51633 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.116 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 9 is printed as 27.9713 and taken as 37.9713. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.

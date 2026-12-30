# Zoom lens, 10 elements, 39.07 to 111.86 mm, f/3.5 to 8.2

- lens: US5815320A/example-12
- source: US5815320A
- example: Example 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.07 to 111.86
- f_number: 3.5 to 8.2
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 39.07 to 111.86 mm at f/3.5 to 8.2, with a half field of 29
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.07 | 3.5 | 29 | 2.5 | 3.76 | 13.82 | 6.156554 |
| 2 | 111.86 | 8.2 | not given | 22.34 | 1.57 | 0.99 | 48.365198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.24 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 22.42 | 2.8 | 1.48749 / 70.2 | element 2 |
| 3 | 263.66 | d3 | air |  |
| 4 | infinity | 2.75 | air | stop |
| 5 | -15.71 | 0.8 | 1.7432 / 49.3 | element 3 |
| 6 | 17.56 | 2.2 | 1.48749 / 70.2 | element 4 |
| 7 | -38.95 | 1.26 | air |  |
| 8 | 93.44 | 2.36 | 1.84666 / 23.8 | element 5 |
| 9 | -25.24 | d9 | air |  |
| 10 | 188.68 | 1.1 | 1.84666 / 23.8 | element 6 |
| 11 | 14.87 | 4.5 | 1.713 / 53.8 | element 7 |
| 12 | -24.97 | d12 | air |  |
| 13 | -32.62 | 2.8 | 1.84666 / 23.8 | element 8 |
| 14 | -19.22 | 0.15 | air |  |
| 15 | -26.53 | 1.4 | 1.6935 / 53.2 | element 9 |
| 16 | 226.61 | 5.56 | air |  |
| 17 | -16.01 | 1.7 | 1.7432 / 49.3 | element 10 |
| 18 | -41.29 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.07 | mm | 0.156 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 111.86 | mm | 0.447 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as -226.61 and taken as 226.61. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.

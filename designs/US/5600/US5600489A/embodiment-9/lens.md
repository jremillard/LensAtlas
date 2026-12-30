# Zoom lens, 6 elements, 210 to 185 mm, f/6.4

- lens: US5600489A/embodiment-9
- source: US5600489A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 210 to 185
- f_number: 6.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Copying zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 210 to 185 mm at f/6.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 210 | 6.4 | not given | 1.8 | 3.3 | 6.7 | 2.94 | 184.477321 |
| 2 | 185 | 6.4 | not given | 17.73 | 3.65 | 6.35 | 12.92 | 155.038471 |
| 3 | 185 | 6.4 | not given | 15.5 | 3.5 | 6.5 | 15 | 151.558839 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.26 | 2.79 | 1.5168 / 64.2 | element 1 |
| 2 | -1684.49 | d2 | air |  |
| 3 | 53.49 | 6.5 | 1.713 / 53.9 | element 2 |
| 4 | 145.04 | 0.5 | air |  |
| 5 | 97 | 5 | 1.624 / 60.3 | element 3 |
| 6 | 160.84 | d6 | air |  |
| 7 | -194.71 | 4.25 | 1.5927 / 35.5 | element 4 |
| 8 | 44.91 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 84.84 | 6.5 | 1.7725 / 49.8 | element 5 |
| 11 | -134.57 | d11 | air |  |
| 12 | 153.06 | 3.59 | 1.5182 / 59 | element 6 |
| 13 | 79.88 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 210 | mm | 0.84 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 185 | mm | 0.74 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 185 | mm | 0.74 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 1 is printed as 3.79 and taken as 2.79. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

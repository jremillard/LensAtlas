# Zoom lens, 15 elements, 292.5 to 102.5 mm, f/5.6

- lens: US4492437A/embodiment-5
- source: US4492437A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 292.5 to 102.5
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 292.5 to 102.5 mm at f/5.6. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 292.5 | 5.6 | not given | 45.875 | 1.35 | 13 | 69.02975 |
| 2 | 170 | 5.6 | not given | 29.279 | 28.688 | 2.258 | 69.031644 |
| 3 | 102.5 | 5.6 | not given | 2.5 | 44.073 | 13.652 | 69.032967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.272 | 5.5 | 1.48749 / 70.15 | element 1 |
| 2 | -401.027 | 0.15 | air |  |
| 3 | 92.639 | 6.3 | 1.48749 / 70.15 | element 2 |
| 4 | -1165.622 | 2.3 | 1.80518 / 25.43 | element 3 |
| 5 | 211.609 | d5 | air |  |
| 6 | 758.633 | 4 | 1.80518 / 25.43 | element 4 |
| 7 | -54.859 | 1.4 | 1.60311 / 60.74 | element 5 |
| 8 | 58.804 | 4 | air |  |
| 9 | -49.896 | 1.4 | 1.713 / 53.93 | element 6 |
| 10 | 132.829 | d10 | air |  |
| 11 | 168.37 | 5 | 1.58913 / 61.11 | element 7 |
| 12 | -30.739 | 1.3 | 1.8075 / 35.45 | element 8 |
| 13 | -60.998 | d13 | air | stop |
| 14 | 241.851 | 4.076 | 1.5168 / 64.12 | element 9 |
| 15 | -70.06 | 0.1 | air |  |
| 16 | 50.061 | 3.752 | 1.5168 / 64.12 | element 10 |
| 17 | -135.377 | 1.234 | 1.8075 / 35.45 | element 11 |
| 18 | 110.961 | 33.844 | air |  |
| 19 | -70.217 | 2.8 | 1.70055 / 30.11 | element 12 |
| 20 | -27.5 | 1.171 | 1.67 / 57.07 | element 13 |
| 21 | -104.599 | 0.91 | air |  |
| 22 | 166.599 | 1 | 1.78831 / 47.32 | element 14 |
| 23 | 44.766 | 13.8 | air |  |
| 24 | -520.697 | 4 | 1.5168 / 64.12 | element 15 |
| 25 | -66.521 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 292.5 | mm | 1.17 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 2 is printed as 401.027 and taken as -401.027. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.

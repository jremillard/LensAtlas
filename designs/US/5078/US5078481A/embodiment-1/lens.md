# Zoom lens, 11 elements, 36.2 to 136 mm, f/3.6 to 8.1

- lens: US5078481A/embodiment-1
- source: US5078481A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 136
- f_number: 3.6 to 8.1
- half_field_deg: 30.95 to 9.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 11
elements with spherical surfaces only. The focal length is 36.2 to 136 mm at f/3.6 to 8.1, with a
half field of 30.95 to 9.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | 30.95 | 21.3 | 7.91 | 0.57 | 8.484075 |
| 2 | 80.67 | not given | not given | 8.47 | 1.59 | 30.65 | 13.520479 |
| 3 | 136 | 8.1 | 9.05 | 0.98 | 0.31 | 64.74 | 20.593158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -86.73 | 1.75 | 1.83481 / 42.7 | element 1 |
| 2 | 27.35 | 2.45 | air |  |
| 3 | 30.71 | 4.06 | 1.74077 / 27.8 | element 2 |
| 4 | 435.93 | d4 | air |  |
| 5 | 37.35 | 3.68 | 1.51633 / 64.1 | element 3 |
| 6 | -82.08 | 0.2 | air |  |
| 7 | 26.27 | 6.47 | 1.58267 / 46.4 | element 4 |
| 8 | -26.69 | 1.61 | 1.84666 / 23.9 | element 5 |
| 9 | 145.91 | 3.67 | air |  |
| 10 | infinity | 2.72 | air | stop |
| 11 | 49.89 | 1.33 | 1.834 / 37.2 | element 6 |
| 12 | 22.45 | 0.56 | air |  |
| 13 | 35.92 | 2.26 | 1.68893 / 31.1 | element 7 |
| 14 | -66.58 | d14 | air |  |
| 15 | 133.06 | 2.27 | 1.58144 / 40.8 | element 8 |
| 16 | -35.97 | 0.2 | air |  |
| 17 | 116.48 | 1.3 | 1.834 / 37.2 | element 9 |
| 18 | 36.81 | 6.38 | air |  |
| 19 | -13.61 | 1.5 | 1.60311 / 60.7 | element 10 |
| 20 | -3844.91 | d20 | air |  |
| 21 | 163.31 | 4.83 | 1.60311 / 60.7 | element 11 |
| 22 | -106.34 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 80.67 | mm | 0.323 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 18 is printed as -36.81 and taken as 36.81. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

# Zoom lens, 12 elements, 217.12 to 310.56 mm, f/4.5

- lens: US5257134A/example-1
- source: US5257134A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 217.12 to 310.56
- f_number: 4.5
- half_field_deg: 20.8 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 217.12 to 310.56 mm at f/4.5, with a half field of 20.8 to 14.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d26 |
|---|---|---|---|---|---|---|
| 1 | 217.12 | 4.5 | 20.8 | 5.07 | 53.55 | 338.64948 |
| 2 | 259.64 | 4.5 | not given | 16.15 | 34.08 | 346.903757 |
| 3 | 310.56 | 4.5 | 14.9 | 24.17 | 11.92 | 361.185826 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.39 | 6.65 | 1.80518 / 25.4 | element 1 |
| 2 | 93.62 | 17.4 | 1.51633 / 64.1 | element 2 |
| 3 | 1018.72 | 0.2 | air |  |
| 4 | 170.6 | 9.55 | 1.51633 / 64.1 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -1182.18 | 3.6 | 1.60311 / 60.7 | element 4 |
| 7 | 55.99 | 12.06 | air |  |
| 8 | -193.57 | 3.1 | 1.6968 / 55.5 | element 5 |
| 9 | 159.9 | 2.01 | air |  |
| 10 | 96.01 | 8.9 | 1.74077 / 27.8 | element 6 |
| 11 | 88499.31 | 17.02 | air |  |
| 12 | -81.48 | 13.8 | 1.51633 / 64.1 | element 7 |
| 13 | -96.42 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 190.63 | 10.3 | 1.60311 / 60.7 | element 8 |
| 16 | -217.99 | 9.87 | air |  |
| 17 | -120.4 | 4 | 1.66998 / 39.3 | element 9 |
| 18 | -370.9 | 46.64 | air |  |
| 19 | -326.66 | 4.2 | 1.834 / 37.2 | element 10 |
| 20 | 326.66 | 2.54 | air |  |
| 21 | 5050.18 | 9.85 | 1.497 / 81.6 | element 11 |
| 22 | -123.29 | 0.2 | air |  |
| 23 | 270.76 | 13.05 | 1.48749 / 70.2 | element 12 |
| 24 | -172.04 | 5 | air |  |
| 25 | infinity | 15 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 217.12 | mm | 0.868 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 259.64 | mm | 1.04 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 310.56 | mm | 1.24 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 13 is printed as 96.42 and taken as -96.42. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

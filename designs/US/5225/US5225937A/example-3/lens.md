# Zoom lens, 14 elements, 1 to 7.5 mm, f/2.07 to 2.7

- lens: US5225937A/example-3
- source: US5225937A
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.5
- f_number: 2.07 to 2.7
- half_field_deg: 25.4 to 3.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 7.5 mm at f/2.07 to 2.7, with a half field of 25.4 to 3.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.07 | 25.4 | 0.11 | 2.3 | 0.18 | 0.660681 |
| 2 | 2.4 | not given | not given | 1.29 | 0.76 | 0.55 | 0.661336 |
| 3 | 7.5 | 2.7 | 3.65 | 2.1 | 0.39 | 0.12 | 0.638217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.204 | 0.1582 | 1.80518 / 25.4 | element 1 |
| 2 | 3.206 | 0.7006 | 1.51633 / 64.1 | element 2 |
| 3 | -7.385 | 0.0226 | air |  |
| 4 | 2.648 | 0.3729 | 1.6968 / 55.5 | element 3 |
| 5 | 8.786 | d5 | air |  |
| 6 | 6.232 | 0.0791 | 1.7725 / 49.6 | element 4 |
| 7 | 1.062 | 0.3367 | air |  |
| 8 | -1.283 | 0.0791 | 1.6968 / 55.5 | element 5 |
| 9 | 1.283 | 0.3051 | 1.84666 / 23.9 | element 6 |
| 10 | 19.406 | d10 | air |  |
| 11 | -2.432 | 0.0904 | 1.6968 / 55.5 | element 7 |
| 12 | -17.832 | d12 | air |  |
| 13 | 6.246 | 0.3277 | 1.65844 / 50.9 | element 8 |
| 14 | -2.291 | 0.1695 | air |  |
| 15 | infinity | 0.226 | air | stop |
| 16 | 3.439 | 0.3164 | 1.62374 / 47.1 | element 9 |
| 17 | -4.698 | 0.0979 | air |  |
| 18 | -2.106 | 0.1017 | 1.84666 / 23.9 | element 10 |
| 19 | -31.449 | 0.0169 | air |  |
| 20 | 2.521 | 0.2938 | 1.63854 / 55.4 | element 11 |
| 21 | -7.659 | 1.5106 | air |  |
| 22 | 45.911 | 0.0791 | 1.834 / 37.2 | element 12 |
| 23 | 1.316 | 0.089 | air |  |
| 24 | 4.423 | 0.2147 | 1.51633 / 64.1 | element 13 |
| 25 | -2.99 | 0.0169 | air |  |
| 26 | 1.357 | 0.3051 | 1.57099 / 50.8 | element 14 |
| 27 | -81.822 | 0.565 | air |  |
| 28 | infinity | 0.678 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 23 is printed as 1.136 and taken as 1.316. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

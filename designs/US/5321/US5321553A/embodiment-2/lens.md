# Zoom lens, 11 elements, 36 to 68 mm, f/3.3 to 4.5

- lens: US5321553A/embodiment-2
- source: US5321553A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.3 to 4.5
- half_field_deg: 31.3 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 36 to 68 mm at f/3.3 to 4.5, with a half field of 31.3 to 17.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d19 |
|---|---|---|---|---|---|
| 1 | 36 | 3.3 | 31.3 | 48.091 | 42.701266 |
| 2 | not given | not given | not given | 25.417 | 54.202842 |
| 3 | 68 | 4.5 | 17.6 | 12.798 | 66.250425 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.342 | 7 | 1.69895 / 30.04 | element 1 |
| 2 | -202.742 | 2.5 | air |  |
| 3 | -194.411 | 1.493 | 1.7481 / 52.3 | element 2 |
| 4 | 37.731 | d4 | air |  |
| 5 | 59.25 | 1.2 | 1.7409 / 52.3 | element 3 |
| 6 | 32.104 | 3.6 | air |  |
| 7 | 31.99 | 7 | 1.62041 / 60.14 | element 4 |
| 8 | -66.819 | 0.5 | air |  |
| 9 | 22.906 | 5 | 1.62041 / 60.14 | element 5 |
| 10 | -54.14 | 1.2 | 1.744 / 45 | element 6 |
| 11 | 47.588 | 10.048 | air |  |
| 12 | -50.947 | 1.5 | 1.7495 / 35.19 | element 7 |
| 13 | 26.694 | 4 | air |  |
| 14 | -151.83 | 2 | 1.79504 / 28.57 | element 8 |
| 15 | -35 | 1 | 1.80411 / 46.55 | element 9 |
| 16 | -41.303 | 0.2 | air |  |
| 17 | 99.411 | 4.5 | 1.77279 / 49.45 | element 10 |
| 18 | -14.213 | 1.7 | 1.72342 / 37.9 | element 11 |
| 19 | -133.381 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Misprint corrected: the thickness of surface 2 is printed as 1.5 and taken as 2.5. As printed, the
  focal length does not follow from the table. A program tried every single wrong digit, lost sign
  and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

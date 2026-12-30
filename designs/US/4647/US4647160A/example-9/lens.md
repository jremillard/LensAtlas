# Zoom lens, 13 elements, 100 to 282.8 mm, f/4

- lens: US4647160A/example-9
- source: US4647160A
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 282.8
- f_number: 4
- half_field_deg: 37.2 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized wide angle zoom objective". It
has 13 elements with spherical surfaces only. The focal length is 100 to 282.8 mm at f/4, with a
half field of 37.2 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d21 | d24 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4 | 37.2 | 148.058 | 12.651 | 125.809026 |
| 2 | 189.7 | 4 | not given | 41.857 | 76.983 | 125.816737 |
| 3 | 282.8 | 4 | 14.7 | 2.854 | 143.79 | 125.831902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 454.86 | 17.61 | 1.58913 / 61 | element 1 |
| 2 | infinity | 0.52 | air |  |
| 3 | 258.52 | 6.65 | 1.804 / 46.6 | element 2 |
| 4 | 77.29 | 30.08 | air |  |
| 5 | 1060.71 | 18.75 | 1.63636 / 35.4 | element 3 |
| 6 | -209.21 | 1.72 | air |  |
| 7 | -181.99 | 4.86 | 1.816 / 46.6 | element 4 |
| 8 | 315.91 | 6.32 | air |  |
| 9 | 130.35 | 10.2 | 1.84666 / 23.9 | element 5 |
| 10 | 237.08 | d10 | air |  |
| 11 | 172.07 | 12.4 | 1.6516 / 58.6 | element 6 |
| 12 | -2054.55 | 8.41 | air |  |
| 13 | 95.77 | 13.37 | 1.6516 / 58.6 | element 7 |
| 14 | 258.71 | 0.52 | air |  |
| 15 | 93.62 | 13.89 | 1.6516 / 58.6 | element 8 |
| 16 | 274.4 | 4.03 | air |  |
| 17 | -15615.92 | 11.78 | 1.84666 / 23.9 | element 9 |
| 18 | -311.75 | 5.17 | 1.80518 / 25.4 | element 10 |
| 19 | 59.55 | 10.65 | air |  |
| 20 | 376.39 | 11.37 | 1.7495 / 35.3 | element 11 |
| 21 | -183.24 | d21 | air |  |
| 22 | -157.12 | 4.48 | 1.816 / 46.6 | element 12 |
| 23 | -2321.56 | 13.89 | 1.58144 / 40.7 | element 13 |
| 24 | -128.98 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 189.7 | mm | 0.759 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 282.8 | mm | 1.13 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 7 is printed as 181.99 and taken as -181.99. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.

# Zoom lens, 8 elements, 39.16 to 104.74 mm, f/4.13 to 8.26

- lens: US5574599A/example-1
- source: US5574599A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.16 to 104.74
- f_number: 4.13 to 8.26
- half_field_deg: 28.9 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 8
elements with spherical surfaces only. The focal length is 39.16 to 104.74 mm at f/4.13 to 8.26,
with a half field of 28.9 to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.16 | 4.13 | 28.9 | 21.83 | 12.46 | 19.628988 |
| 2 | 50 | not given | not given | 14.53 | 11.08 | 27.341784 |
| 3 | 104.74 | 8.26 | 11.65 | 0.8 | 6.64 | 66.496773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -141.207 | 1.35 | 1.7859 / 44.2 | element 1 |
| 2 | 21.077 | 2.53 | air |  |
| 3 | 24.944 | 3.2 | 1.80518 / 25.4 | element 2 |
| 4 | 76.172 | d4 | air |  |
| 5 | 44.548 | 2.7 | 1.48749 / 70.2 | element 3 |
| 6 | -44.548 | 0.15 | air |  |
| 7 | 16.7 | 4.8 | 1.48749 / 70.2 | element 4 |
| 8 | 76.076 | 0.77 | air |  |
| 9 | -59.744 | 5.86 | 1.84666 / 23.9 | element 5 |
| 10 | 19.546 | 0.44 | air |  |
| 11 | 31.964 | 3.46 | 1.69895 / 30.1 | element 6 |
| 12 | -31.964 | d12 | air |  |
| 13 | -32.895 | 2.5 | 1.74077 / 27.8 | element 7 |
| 14 | -21.063 | 5.91 | air |  |
| 15 | -16.85 | 1.2 | 1.713 / 53.8 | element 8 |
| 16 | -71.379 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.16 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 104.74 | mm | 0.419 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as -17.379 and taken as -71.379. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: the drawing has it at the letters SP. The text puts it inside the second lens unit (surfaces
  5 to 12), but does not print the distance.

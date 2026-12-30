# Wide-angle lens, 13 elements, 1 mm, f/2.8

- lens: US4381888A/example-2
- source: US4381888A
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 52
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Retrofocus type large aperture wide
angle objective". It has 13 elements with spherical surfaces only. The focal length is 1 mm at
f/2.8, with a half field of 52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7267 | 0.2859 | 1.65844 / 50.9 | element 1 |
| 2 | 9.4579 | 0.0057 | air |  |
| 3 | 1.7204 | 0.0857 | 1.713 / 53.9 | element 2 |
| 4 | 0.8059 | 0.3409 | air |  |
| 5 | 2.2325 | 0.0686 | 1.7725 / 49.6 | element 3 |
| 6 | 0.8596 | 0.2231 | air |  |
| 7 | 4.852 | 0.1429 | 1.6825 / 44.7 | element 4 |
| 8 | -4.1846 | 0.0743 | air |  |
| 9 | 1.692 | 0.0571 | 1.7725 / 49.6 | element 5 |
| 10 | 0.6736 | 0.1781 | air |  |
| 11 | 2.0083 | 0.2287 | 1.69895 / 30.1 | element 6 |
| 12 | -2.5651 | 0.6362 | 1.58921 / 41.1 | element 7 |
| 13 | -0.8941 | 0.1142 | air |  |
| 14 | 8.63 | 0.4174 | 1.51633 / 64.1 | element 8 |
| 15 | -0.9149 | 0.0571 | 1.7552 / 27.5 | element 9 |
| 16 | 4.8257 | 0.0457 | air |  |
| 17 | -2.7075 | 0.1372 | 1.51633 / 64.1 | element 10 |
| 18 | -1.2062 | 0.0057 | air |  |
| 19 | -1.9853 | 0.0571 | 1.8061 / 40.9 | element 11 |
| 20 | 1.6297 | 0.3545 | 1.51633 / 64.1 | element 12 |
| 21 | -1.0958 | 0.0057 | air |  |
| 22 | -58.306 | 0.1887 | 1.7725 / 49.6 | element 13 |
| 23 | -2.0181 | 2.108768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Misprint corrected: the radius of surface 13 is printed as 0.8941 and taken as -0.8941. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Stop: the text puts it in the space between the second and third lens groups, but does not print
  the distance.

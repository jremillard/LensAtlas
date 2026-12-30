# Zoom lens, 11 elements, 34.3 to 139.26 mm, f/3.5 to 9

- lens: US5289317A/example-25
- source: US5289317A
- example: Example 25, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.3 to 139.26
- f_number: 3.5 to 9
- half_field_deg: 32.2 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 34.3 to 139.26 mm at f/3.5 to 9, with a half field of
32.2 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 34.3 | 3.5 | 32.2 | 25.75 | 10.57 | 10.987008 |
| 2 | 79.45 | not given | not given | 7.47 | 5.32 | 42.614225 |
| 3 | 139.26 | 9 | 8.8 | 1.03 | 2.92 | 82.911176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.76 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 28.21 | 2 | air |  |
| 3 | 30.66 | 4 | 1.75604 / 25 | element 2 |
| 4 | 174.67 | d4 | air |  |
| 5 | 2510.44 | 2.73 | 1.497 / 81.6 | element 3 |
| 6 | -43.69 | 0.16 | air |  |
| 7 | 34.42 | 3.21 | 1.51742 / 52.4 | element 4 |
| 8 | -46.88 | 1.07 | 1.84666 / 23.9 | element 5 |
| 9 | 1364.49 | 0.16 | air |  |
| 10 | 14.79 | 3.78 | 1.617 / 62.8 | element 6 |
| 11 | 53.52 | 1.62 | air |  |
| 12 | infinity | 0.72 | air | stop |
| 13 | -169.23 | 3.91 | 1.834 / 37.2 | element 7 |
| 14 | 14.37 | 0.92 | air |  |
| 15 | 24.83 | 2.73 | 1.62045 / 38.1 | element 8 |
| 16 | -37 | d16 | air |  |
| 17 | -62.25 | 3 | 1.5927 / 35.3 | element 9 |
| 18 | -18.34 | 2.45 | air |  |
| 19 | -17.86 | 1.2 | 1.72916 / 54.7 | element 10 |
| 20 | -75.25 | 4.45 | air |  |
| 21 | -14.46 | 1.2 | 1.48749 / 70.2 | element 11 |
| 22 | -31.06 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.3 | mm | 0.137 | printed | lens table of Example 25 in text.md |
| f_2 | focal length | position 2 | 79.45 | mm | 0.318 | printed | lens table of Example 25 in text.md |
| f_3 | focal length | position 3 | 139.26 | mm | 0.557 | printed | lens table of Example 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 79.8965), `f_3`
  (calculated 140.534). The patent means something else, or the number was misread.
- Misprint corrected: the thickness of surface 13 is printed as 3.11 and taken as 3.91. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.

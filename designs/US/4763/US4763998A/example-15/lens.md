# Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.78

- lens: US4763998A/example-15
- source: US4763998A
- example: Example 15, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.78
- half_field_deg: 28.2 to 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.78, with a half field of
28.2 to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 28.2 | 0.2701 | 2.0893 | 1.6853 | 0.3828 | 0.342572 |
| 2 | 2.76 | not given | not given | 1.6098 | 0.7496 | 1.0109 | 1.0572 | 0.342555 |
| 3 | 5.52 | 1.78 | 5.5 | 2.1797 | 0.1797 | 0.3438 | 1.7242 | 0.342629 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5397 | 0.2201 | 1.80518 / 25.4 | element 1 |
| 2 | 4.6294 | 0.7847 | 1.51633 / 64.1 | element 2 |
| 3 | -8.3162 | 0.0144 | air |  |
| 4 | 3.1504 | 0.3923 | 1.63854 / 55.4 | element 3 |
| 5 | 10.0607 | d5 | air |  |
| 6 | -12.4582 | 0.1148 | 1.7859 / 44.2 | element 4 |
| 7 | 1.6793 | 0.3636 | air |  |
| 8 | -2.3591 | 0.1053 | 1.60311 / 60.7 | element 5 |
| 9 | 1.9954 | 0.3445 | 1.84666 / 23.9 | element 6 |
| 10 | 33.9903 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.9294 | 0.3923 | 1.65844 / 50.9 | element 7 |
| 13 | -2.8614 | 0.0144 | air |  |
| 14 | 3.4504 | 0.5742 | 1.65844 / 50.9 | element 8 |
| 15 | -2.4751 | 0.1244 | 1.84666 / 23.9 | element 9 |
| 16 | -15.4552 | d16 | air |  |
| 17 | -1.9267 | 0.1148 | 1.51633 / 64.1 | element 10 |
| 18 | 17.7685 | 0.7273 | air |  |
| 19 | 10.5337 | 0.4402 | 1.65844 / 50.9 | element 11 |
| 20 | -2.6152 | 0.2947 | air |  |
| 21 | 8.5295 | 0.1148 | 1.84666 / 23.9 | element 12 |
| 22 | 1.763 | 0.3254 | air |  |
| 23 | 26.8853 | 0.3254 | 1.62299 / 58.2 | element 13 |
| 24 | -2.9308 | 0.0144 | air |  |
| 25 | 1.9921 | 0.5167 | 1.62299 / 58.2 | element 14 |
| 26 | -338.6609 | 0.4785 | air |  |
| 27 | infinity | 0.5263 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 2.76 | mm | 0.011 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

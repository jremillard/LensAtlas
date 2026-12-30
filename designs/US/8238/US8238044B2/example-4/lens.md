# Camera lens, 15 elements, 219.988 mm, f/2.04

- lens: US8238044B2/example-4
- source: US8238044B2
- example: Example 4, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 219.988
- f_number: 2.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, imaging apparatus, and method for
manufacturing imaging lens". It has 15 elements with spherical surfaces only. The focal length is
219.988 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.3171 | 15 | 1.729157 / 54.66 | element 1 |
| 2 | -463.5027 | 0.3 | air |  |
| 3 | 118.397 | 16 | 1.59319 / 67.9 | element 2 |
| 4 | 911.5383 | 3.8 | air |  |
| 5 | -639.7392 | 3.8506 | 1.85026 / 32.35 | element 3 |
| 6 | 223.5223 | 9.1199 | air |  |
| 7 | 125.4664 | 12.8 | 1.456 / 91.2 | element 4 |
| 8 | -684.1438 | 0.1594 | air |  |
| 9 | 92.1119 | 3.8506 | 1.788001 / 47.38 | element 5 |
| 10 | 49.913 | 14.5 | 1.49782 / 82.52 | element 6 |
| 11 | 210.979 | 8.93482 | air |  |
| 12 | -4316.8254 | 3.0805 | 1.696797 / 55.52 | element 7 |
| 13 | 81.5657 | 5.6 | air |  |
| 14 | -477.8628 | 2.9704 | 1.696797 / 55.52 | element 8 |
| 15 | 45.3786 | 7.5 | 1.84666 / 23.78 | element 9 |
| 16 | 85.1484 | 48.67817 | air |  |
| 17 | infinity | 38.99927 | air | stop |
| 18 | 146.105 | 6.5 | 1.49782 / 82.52 | element 10 |
| 19 | -134.0472 | 0.3 | air |  |
| 20 | 96.7435 | 12 | 1.603001 / 65.46 | element 11 |
| 21 | -60.575 | 1.9803 | 1.7495 / 35.04 | element 12 |
| 22 | -183.0858 | 9.8706 | air |  |
| 23 | -118.1879 | 2.2003 | 1.69895 / 30.13 | element 13 |
| 24 | 50.6161 | 10.7983 | air |  |
| 25 | 84.1488 | 11.5 | 1.7495 / 35.04 | element 14 |
| 26 | -60.1396 | 0.11 | air |  |
| 27 | -71.7556 | 2.2003 | 1.48749 / 70.45 | element 15 |
| 28 | 444.5196 | 58.6015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 219.98771 | mm | 0.88 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 58.6015 | mm | 0.234 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11, 16, 17, 22 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.

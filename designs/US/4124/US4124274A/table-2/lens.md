# Front part of a zoom lens with two moving focusing groups, 58.2 to 49.2 mm

- lens: US4124274A/table-2
- source: US4124274A
- example: Tables 2 and 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 49.23 to 58.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having closeup focusing control".
It has 7 elements with spherical surfaces only. The focal length is 49.23 to 58.2 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d8 | d14 |
|---|---|---|---|---|
| 1 | 58.2 | 5.64 | 10.47 | 85.08579 |
| 2 | 49.23 | 15.54 | 6.07 | 77.12512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.18 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 40 | 18.35 | air |  |
| 3 | -134.4 | 2.2 | 1.64 / 60.2 | element 2 |
| 4 | 104.56 | 0.2 | air |  |
| 5 | 63.59 | 6.52 | 1.7552 / 27.5 | element 3 |
| 6 | 118.37 | d6 | air |  |
| 7 | -255.4 | 7.41 | 1.64 / 60.2 | element 4 |
| 8 | -71.81 | d8 | air |  |
| 9 | 90.87 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 44.33 | 0.25 | air |  |
| 11 | 45.3 | 10.7 | 1.64 / 60.2 | element 6 |
| 12 | 15578.94 | 0.2 | air |  |
| 13 | 61.73 | 8.23 | 1.64 / 60.2 | element 7 |
| 14 | -369.63 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 58.2 | mm | 0.233 | printed | Tables 2 and 3 in text.md |
| f_2 | focal length | position 2 | 49.23 | mm | 0.197 | printed | Tables 2 and 3 in text.md |
| f_a | focal length of the first moving group | surfaces 1 to 6 | -57.12 | mm | 0.2 | printed | text.md, Table 2: F_1 |
| f_b | focal length of the second moving group | surfaces 7 to 8 | 153.67 | mm | 0.3 | printed | text.md, Table 2: f_2 |
| f_c | focal length of the fixed front group | surfaces 9 to 14 | 62.85 | mm | 0.1 | printed | text.md, Table 2: f_3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the front part that does the focusing. The second position belongs to an object at 305.7 mm;
  the printed focal lengths are those of the front part. This file has the object at infinity for
  both.
- The table was read by an AI from the text of the patent and traced before it was taken.

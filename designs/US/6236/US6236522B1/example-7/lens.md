# Zoom lens, 5 elements, 39.141 to 87.291 mm, f/4.64 to 7.63

- lens: US6236522B1/example-7
- source: US6236522B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.141 to 87.291
- f_number: 4.64 to 7.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 39.141 to 87.291 mm at f/4.64 to 7.63. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 39.141 | 4.644 | not given | 2.872 | 16.174 | 9.213166 |
| 2 | 58.447 | 5.926 | not given | 11.2 | 7.924 | 24.160258 |
| 3 | 87.291 | 7.63 | not given | 17.803 | 1.2 | 45.286219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7631 | 3.2 | 1.72916 / 54.68 | element 1 |
| 2 | 66.7106 | 1.7 | 1.84666 / 23.78 | element 2 |
| 3 | 31.7869 | d3 | air |  |
| 4 | infinity | 4.6152 | air | stop |
| 5 | -7.4599 | 1.2486 | 1.58144 / 40.75 | element 3 |
| 6 | -8.7908 | 0.1249 | air |  |
| 7 | -91.5532 | 4.752 | 1.43875 / 94.99 | element 4 |
| 8 | -11.9919 | d8 | air | asphere |
| 9 | -16.6576 | 1.8 | 1.456 / 90.33 | element 5, asphere |
| 10 | 173.8937 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.2798 | 7.0451E-05 | 1.0425E-06 | -1.214E-08 | 1.8605E-10 |
| 9 | 0.4987 | 4.2947E-05 | 6.5596E-07 | -5.2255E-09 | 2.2014E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.141 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.214 | mm | 0.0369 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 58.447 | mm | 0.234 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.159 | mm | 0.0966 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 87.291 | mm | 0.349 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.286 | mm | 0.181 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

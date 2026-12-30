# Zoom lens, 9 elements, 18.6 mm, f/3.4

- lens: US7253966B2/table-3
- source: US7253966B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.6
- f_number: 3.4
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.6 mm at f/3.4, with a half field of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 40.43 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 417.869 | 3.06 | 1.64769 / 33.8 | element 1 |
| 2 | -417.869 | 0.3 | air |  |
| 3 | 52.769 | 1.2 | 1.713 / 53.9 | element 2 |
| 4 | 16.014 | 6.1 | air |  |
| 5 | 40.377 | 1 | 1.78964 / 44.6 | element 3 |
| 6 | 17.579 | 3.48 | air |  |
| 7 | 33.22 | 3.68 | 1.80094 / 25.5 | element 4 |
| 8 | 129.96 | 0.2 | air |  |
| 9 | 58.685 | 1.9 | 1.52538 / 56.3 | element 5 |
| 10 | 58.914 | 41.03 | air | asphere |
| 11 | 33.947 | 2.31 | 1.60311 / 60.7 | element 6 |
| 12 | -150.945 | 0.28 | air |  |
| 13 | 20.221 | 4.58 | 1.53005 / 65.2 | element 7 |
| 14 | 3654.436 | 1.53 | air |  |
| 15 | -54.618 | 6 | 1.6727 / 32.1 | element 8 |
| 16 | 16.779 | 1.13 | air |  |
| 17 | 44.964 | 5.3 | 1.51742 / 52.4 | element 9 |
| 18 | -25.303 | 37.405899 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.9175E-05 | -3.6407E-08 | -7.0866E-10 | 5.5257E-12 | -1.9195E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.6 | mm | 0.0744 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.4 | mm | 0.15 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

# Zoom lens, 9 elements, 7.4 to 21.3 mm, f/2.8 to 4.7

- lens: US6771430B2/example-4
- source: US6771430B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 21.3
- f_number: 2.8 to 4.7
- half_field_deg: 38.7 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 7.4 to 21.3 mm at f/2.8 to 4.7, with a half field of 38.7 to
15.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.8 | 38.7 | 15.5716 | 9.5 | 6.7504 | 1.027208 |
| 2 | 13 | 3.6 | 24 | 1 | 9.5 | 13.173 | 1.026657 |
| 3 | 21.3 | 4.7 | 15.1 | 1 | 2 | 22.6956 | 1.019681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0783 | 1.5 | 1.74014 / 49.18 | element 1 |
| 2 | 7.6961 | 5.8 | air | asphere |
| 3 | -155.8785 | 0.9 | 1.58913 / 61.18 | element 2 |
| 4 | 31.7824 | 0.55 | air |  |
| 5 | 16.8801 | 2.2 | 1.80518 / 25.43 | element 3 |
| 6 | 44.0584 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | infinity | 1.9 | air |  |
| 9 | 8.8511 | 2.45 | 1.6935 / 53.22 | element 4, asphere |
| 10 | -166.6376 | 0.1 | air |  |
| 11 | 13.4713 | 2.3 | 1.713 / 53.85 | element 5 |
| 12 | -13.4713 | 0.9 | 1.8044 / 39.59 | element 6 |
| 13 | 6.8062 | 0.8 | air |  |
| 14 | 22.1392 | 0.9 | 1.834 / 37.17 | element 7 |
| 15 | 6.5885 | 2.45 | 1.60311 / 60.68 | element 8 |
| 16 | -34.6543 | d16 | air |  |
| 17 | 17.0899 | 2.4 | 1.58313 / 59.62 | element 9, asphere |
| 18 | 46.4912 | 1.8 | air |  |
| 19 | infinity | 2.76 | 1.4585 / 68 |  |
| 20 | infinity | 1.441 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9 | 1.2731E-04 | 1.3432E-06 | -7.3559E-09 | 1.3054E-10 |
| 9 | 0 | -1.1327E-04 | -1.12E-06 | 1.6579E-08 | -7.0021E-10 |
| 17 | 0 | -2.5282E-05 | 1.9286E-06 | -4.8517E-08 | 5.5036E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0272 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0266 | mm | 0.0065 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.0196 | mm | 0.0106 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

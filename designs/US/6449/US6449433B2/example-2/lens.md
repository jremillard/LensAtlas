# Zoom lens, 15 elements, 7.5 to 50.6 mm, f/2.48 to 3.6

- lens: US6449433B2/example-2
- source: US6449433B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 50.6
- f_number: 2.48 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 15 elements and 2
aspheric surfaces. The focal length is 7.5 to 50.6 mm at f/2.48 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.48 | not given | 1 | 25.513 | 1 | 2.123 | 2.695866 |
| 2 | 25.5 | 3.07 | not given | 30.739 | 4.405 | 5.669 | 2.989 | 2.706836 |
| 3 | 50.6 | 3.6 | not given | 48.448 | 1 | 4.095 | 8.644 | 2.722943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.012 | 1.2 | 1.7985 / 22.6 | element 1 |
| 2 | 50.059 | 3.893 | 1.4931 / 83.58 | element 2 |
| 3 | 264.139 | 0.1 | air |  |
| 4 | 57.561 | 2.818 | 1.4931 / 83.58 | element 3 |
| 5 | 155.066 | d5 | air |  |
| 6 | 29.965 | 0.8 | 1.7545 / 51.57 | element 4 |
| 7 | 9.032 | 7.57 | air |  |
| 8 | -52.559 | 0.8 | 1.7545 / 51.57 | element 5 |
| 9 | 21.53 | 4.134 | 1.7985 / 22.6 | element 6 |
| 10 | -18.8 | 0.486 | air |  |
| 11 | -15.91 | 0.8 | 1.84666 / 23.82 | element 7 |
| 12 | -107.564 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 13.086 | 1.832 | 1.8075 / 35.43 | element 8 |
| 15 | 84.611 | 3.644 | air |  |
| 16 | 15.627 | 2.756 | 1.7545 / 51.57 | element 9 |
| 17 | -12.357 | 0.8 | 1.84666 / 23.82 | element 10 |
| 18 | 9.111 | 0.1 | air |  |
| 19 | 7.143 | 1.343 | 1.5251 / 56.38 | element 11 |
| 20 | 13.828 | 2.118 | air | asphere |
| 21 | 31.671 | 1.53 | 1.7985 / 22.6 | element 12 |
| 22 | -35.431 | d22 | air |  |
| 23 | 26.961 | 0.8 | 1.85 / 40.04 | element 13 |
| 24 | 9.331 | 2.307 | air |  |
| 25 | 11.028 | 1.289 | 1.7985 / 22.6 | element 14 |
| 26 | 14.503 | d26 | air |  |
| 27 | -130.604 | 1.347 | 1.7985 / 22.6 | element 15 |
| 28 | -33.48 | 0.858 | air |  |
| 29 | infinity | 3 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.4023E-05 | -5.2908E-08 | -2.1921E-09 |
| 20 | 0 | 5.2117E-04 | 4.1505E-06 | 9.8968E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 25.5 | mm | 0.102 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 50.6 | mm | 0.202 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

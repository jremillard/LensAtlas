# Zoom lens, 11 elements, 5.1 to 49 mm, f/3 to 4.1

- lens: US6118592A/example-2
- source: US6118592A
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49
- f_number: 3 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 5
aspheric surfaces. The focal length is 5.1 to 49 mm at f/3 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3 | not given | 0.5 | 4.405 | 4.157 | 1.253 | 4.187455 |
| 2 | 15.8 | 3.95 | not given | 9.373 | 3.462 | 0.27 | 1.096 | 9.031863 |
| 3 | 49 | 4.1 | not given | 17.673 | 0.405 | 0.27 | 0.25 | 10.637954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.066 | 0.5 | 1.84666 / 23.82 | element 1 |
| 2 | 17.952 | 2.463 | 1.48749 / 70.44 | element 2 |
| 3 | -195.422 | 0.303 | air |  |
| 4 | 18.774 | 1.359 | 1.618 / 63.39 | element 3 |
| 5 | 44.271 | d5 | air |  |
| 6 | 10.43 | 0.45 | 1.6968 / 56.47 | element 4 |
| 7 | 3.979 | 3.032 | air |  |
| 8 | -7.126 | 0.45 | 1.6968 / 56.47 | element 5 |
| 9 | 7.367 | 0.116 | air |  |
| 10 | 7.145 | 0.79 | 1.84666 / 23.82 | element 6, asphere |
| 11 | 58.141 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 7.538 | 1.794 | 1.54681 / 50.52 | element 7, asphere |
| 14 | -8.295 | 0.085 | air |  |
| 15 | 14.723 | 0.4 | 1.84666 / 23.82 | element 8 |
| 16 | 5.62 | 0.191 | air |  |
| 17 | 5.326 | 1.964 | 1.48749 / 70.44 | element 9 |
| 18 | -7.077 | d18 | air |  |
| 19 | 11.982 | 0.45 | 1.7725 / 49.77 | element 10, asphere |
| 20 | 4.112 | 3.875 | air | asphere |
| 21 | 5.667 | 1.143 | 1.50553 / 59 | element 11 |
| 22 | 9.421 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -4.41E-04 | -1.4918E-04 | -1.1725E-05 | 0 |
| 11 | 0 | -5.958E-04 | -6.7687E-05 | -1.8862E-05 | 0 |
| 13 | 0 | -2.6134E-03 | -2.7543E-05 | 2.1388E-06 | -1.8519E-08 |
| 19 | 0 | 3.6437E-03 | 2.1687E-04 | -2.6846E-05 | 0 |
| 20 | 0 | 3.8588E-03 | 4.1681E-04 | -3.5432E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm S is between the second and the third group.

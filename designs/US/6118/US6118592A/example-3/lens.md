# Zoom lens, 11 elements, 5.1 to 49 mm, f/3 to 4.1

- lens: US6118592A/example-3
- source: US6118592A
- example: Example 3, in text.md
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
| 1 | 5.1 | 3 | not given | 0.5 | 4.405 | 3.825 | 1.304 | 4.097626 |
| 2 | 15.8 | 3.95 | not given | 8.316 | 3.516 | 0.27 | 1.101 | 8.746073 |
| 3 | 49 | 4.1 | not given | 14.829 | 0.405 | 0.27 | 0.25 | 12.708923 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.782 | 0.5 | 1.84787 / 27.93 | element 1 |
| 2 | 16.353 | 2.96 | 1.50343 / 68.21 | element 2 |
| 3 | -72.101 | 1.323 | air |  |
| 4 | 14.971 | 1.422 | 1.48749 / 70.44 | element 3 |
| 5 | 35.704 | d5 | air |  |
| 6 | 14.96 | 0.45 | 1.7545 / 51.57 | element 4 |
| 7 | 4.355 | 2.296 | air |  |
| 8 | -5.941 | 0.45 | 1.7545 / 51.57 | element 5 |
| 9 | 8.616 | 0.106 | air |  |
| 10 | 8.175 | 0.84 | 1.7985 / 22.6 | element 6, asphere |
| 11 | -33.928 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 6.977 | 1.859 | 1.583 / 53.59 | element 7, asphere |
| 14 | -8.739 | 0.08 | air |  |
| 15 | 12.838 | 0.4 | 1.84764 / 27.04 | element 8 |
| 16 | 4.911 | 0.08 | air |  |
| 17 | 4.942 | 2.046 | 1.48749 / 70.44 | element 9 |
| 18 | -7.117 | d18 | air |  |
| 19 | 13.344 | 0.45 | 1.85 / 40.04 | element 10, asphere |
| 20 | 4.086 | 2.606 | air | asphere |
| 21 | 6.109 | 2.259 | 1.56057 / 41.23 | element 11 |
| 22 | 12.219 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.5707E-04 | -1.0951E-04 | -2.4808E-06 | 0 |
| 11 | 0 | -6.263E-04 | -1.419E-05 | -1.0333E-05 | 0 |
| 13 | 0 | -2.5164E-03 | -7.7037E-06 | -1.3125E-06 | 2.8986E-07 |
| 19 | 0 | 3.5408E-03 | 2.4692E-04 | -1.4905E-05 | 0 |
| 20 | 0 | 3.5055E-03 | 3.8707E-04 | -1.4513E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 13, A8. The table gives 1.3125E-06, and this file uses -1.3125E-06
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 27 times smaller, and over the field 2.5 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm S is between the second and the third group.

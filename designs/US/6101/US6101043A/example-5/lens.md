# Zoom lens, 11 elements, 5.1 to 48.8 mm, f/2.4 to 4.1

- lens: US6101043A/example-5
- source: US6101043A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.8
- f_number: 2.4 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.8 mm at f/2.4 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.4 | not given | 0.5 | 17.892 | 7.976 | 1.311 | 2.299997 |
| 2 | 16 | 3 | not given | 11.37 | 7.023 | 4.481 | 4.806 | 2.293457 |
| 3 | 48.8 | 4.1 | not given | 17.892 | 0.5 | 0.2 | 9.087 | 2.310944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.056 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 27.61 | 4.29 | 1.72579 / 52.59 | element 2 |
| 3 | -748.094 | 0.1 | air |  |
| 4 | 20.898 | 2.42 | 1.4931 / 83.58 | element 3 |
| 5 | 47.005 | d5 | air |  |
| 6 | 21.952 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 7.817 | 5.5 | air |  |
| 8 | -9.045 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 9.919 | 1.784 | 1.84666 / 23.82 | element 6 |
| 10 | -53.111 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 12.961 | 1.642 | 1.7545 / 51.57 | element 7, asphere |
| 13 | -90.941 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 30.925 | d14 | air | asphere |
| 15 | 6.17 | 4.342 | 1.54762 / 63.26 | element 9 |
| 16 | -20.156 | 0.1 | air |  |
| 17 | 78.855 | 1.154 | 1.84879 / 32.11 | element 10, asphere |
| 18 | 8.123 | 0.231 | air | asphere |
| 19 | 5.787 | 3.589 | 1.48749 / 70.44 | element 11 |
| 20 | 6.522 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.4279E-04 | -1.5745E-05 | 3.3159E-07 | 0 |
| 10 | 0 | 3.0792E-04 | -7.6564E-06 | -4.2745E-08 | 7.6414E-09 |
| 12 | 0 | -9.6656E-05 | 1.9736E-05 | -1.9467E-06 | 7.4168E-08 |
| 14 | 0 | -1.5998E-05 | 1.4448E-05 | -1.2448E-06 | 4.5183E-08 |
| 17 | 0 | 1.6025E-04 | -2.6009E-05 | -3.5539E-07 | 0 |
| 18 | 0 | 1.5014E-03 | 5.7682E-06 | 1.5747E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

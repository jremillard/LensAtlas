# Zoom lens, 9 elements, 6.613 to 18.999 mm, f/2.64 to 3.85

- lens: US6185048B1/example-13
- source: US6185048B1
- example: Example 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.613 to 18.999
- f_number: 2.64 to 3.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and
one aspheric surface. The focal length is 6.613 to 18.999 mm at f/2.64 to 3.85. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.613 | 2.64 | not given | 1 | 13.73 | 8.03 | 2.38 | 6.474711 |
| 2 | 11.256 | 3.01 | not given | 8.49 | 6.24 | 5.46 | 3.71 | 7.708201 |
| 3 | 18.999 | 3.85 | not given | 13.22 | 1.5 | 1.3 | 5.53 | 10.078129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.567 | 4.4 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 34.61 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 7.611 | 4.17 | air |  |
| 5 | -26.015 | 0.95 | 1.48749 / 70.23 | element 3 |
| 6 | 9.781 | 3.36 | 1.84666 / 23.78 | element 4 |
| 7 | 77.491 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.059 | 3.46 | 1.58913 / 61.28 | element 5, asphere |
| 10 | -28.867 | 0.2 | air |  |
| 11 | 13.765 | 3.12 | 1.7725 / 49.6 | element 6 |
| 12 | 81.243 | 0.9 | 1.84666 / 23.78 | element 7 |
| 13 | 6.376 | d13 | air |  |
| 14 | 16.883 | 2.54 | 1.804 / 46.57 | element 8 |
| 15 | -22.639 | 0.9 | air |  |
| 16 | -13.83 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | -20.854 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.44569E-04 | 1.63587E-06 | -2.541E-07 | 1.25155E-08 | -2.30862E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.613 | mm | 0.0265 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 11.256 | mm | 0.045 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 18.999 | mm | 0.076 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

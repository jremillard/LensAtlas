# Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-3
- source: US5666233A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 6 elements and 4 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 14.369 | 8.43283 |
| 2 | 63.2 | 6.5 | 18.85 | 7.029 | 30.964317 |
| 3 | 105 | 9.2 | 11.6 | 2.623 | 68.333883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 47 | 1.9 | air |  |
| 3 | -70.156 | 3.7 | 1.834 / 37.16 | element 2 |
| 4 | 30.272 | 6.5 | 1.56873 / 63.16 | element 3 |
| 5 | -13.807 | 0.5 | air |  |
| 6 | 58.868 | 2 | 1.49241 / 57.66 | element 4 |
| 7 | -246.211 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -101.481 | 3 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -37.581 | 4.5 | air | asphere |
| 11 | -11.168 | 1.8 | 1.72916 / 54.68 | element 6 |
| 12 | -56.71 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1667E-04 | -5.2323E-07 | -1.0053E-08 | 8.5837E-11 |
| 7 | 0 | -2.1508E-05 | 1.0243E-07 | -7.1735E-09 | 4.6595E-11 |
| 9 | 0 | 7.5364E-05 | 1.3007E-06 | -1.2154E-08 | 1.0334E-10 |
| 10 | 0 | 2.1055E-05 | 1.3327E-06 | -1.7772E-08 | 1.5466E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31 | mm | 0.124 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.3 | mm | 0.273 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints the exponent of A10 at surface 9 without its minus sign, a fault of
  the text. It is read as negative.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

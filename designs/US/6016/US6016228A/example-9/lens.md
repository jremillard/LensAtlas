# Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 4.061

- lens: US6016228A/example-9
- source: US6016228A
- example: Example 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8 to 4.061
- half_field_deg: 33.406 to 11.236
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and 1
aspheric surface. The focal length is 9 to 27 mm at f/2.8 to 4.061, with a half field of 33.406 to
11.236 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 33.406 | 1 | 21.994 | 15.439 | 3.903 | 2 | 1.289983 |
| 2 | 15.59 | 3.446 | 19.438 | 10.623 | 12.372 | 7.106 | 10.222 | 4.014 | 1.29007 |
| 3 | 27 | 4.061 | 11.236 | 19.994 | 3 | 1.5 | 12.287 | 7.555 | 1.289521 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.9309 | 4.1132 | 1.6968 / 55.53 | element 1 |
| 2 | 304.2787 | d2 | air |  |
| 3 | 59.1093 | 1.2594 | 1.60311 / 60.64 | element 2 |
| 4 | 15.9873 | 4.7799 | air |  |
| 5 | 490.2684 | 1.4164 | 1.51633 / 64.14 | element 3 |
| 6 | 13.5482 | 6.0175 | air |  |
| 7 | 16.319 | 2.976 | 1.84666 / 23.78 | element 4 |
| 8 | 20.7246 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 31.1535 | 5.514 | 1.72916 / 54.68 | element 5 |
| 11 | -18.5118 | 0.0831 | air |  |
| 12 | -17.3577 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | -79.0486 | d13 | air |  |
| 14 | 47.4747 | 3.5 | 1.56384 / 60.67 | element 7 |
| 15 | -23.9047 | d15 | air | asphere |
| 16 | infinity | 21 | 1.51633 / 64.14 | filter or cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 1 | 1.51 / 75 | filter or cover plate |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 0.8 | 1.523 / 55 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 4.3107E-05 | -1.595E-07 | 3.2657E-09 | -2.6829E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

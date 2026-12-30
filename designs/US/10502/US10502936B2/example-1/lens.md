# Zoom lens, 11 elements, 1 to 3.305 mm, f/3.54 to 5.67

- lens: US10502936B2/example-1
- source: US10502936B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.305
- f_number: 3.54 to 5.67
- half_field_deg: 42.79 to 14.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, an optical apparatus, and a
manufacturing method of the zoom lens". It has 11 elements and 7 aspheric surfaces. The focal length
is 1 to 3.305 mm at f/3.54 to 5.67, with a half field of 42.79 to 14.26 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.54324 | 42.7928 | 0.03068 | 1.08005 | 0.25662 | 0.51264 | 0.68196 |
| 2 | 2.12379 | 4.81965 | 21.6632 | 0.77566 | 0.30775 | 0.1566 | 0.22404 | 1.79524 |
| 3 | 3.30461 | 5.66506 | 14.263 | 1.42774 | 0.09204 | 0.12136 | 0.94421 | 1.74808 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7306 | 0.0728 | 1.846663 / 23.78 | element 1 |
| 2 | 2.0783 | 0.3813 | 1.6968 / 55.52 | element 2 |
| 3 | 15.1698 | d3 | air |  |
| 4 | 3.7389 | 0.0607 | 1.816 / 46.59 | element 3 |
| 5 | 0.6576 | 0.4915 | air |  |
| 6 | -2.0572 | 0.1214 | 1.618 / 63.34 | element 4, asphere |
| 7 | 12.1359 | 0.0516 | air | asphere |
| 8 | 1.5528 | 0.1173 | 1.92286 / 20.88 | element 5 |
| 9 | 3.8023 | d9 | air |  |
| 10 | infinity | 0.091 | air | stop |
| 11 | 1.0879 | 0.182 | 1.6972 / 53.29 | element 6, asphere |
| 12 | 2.5168 | 0.0061 | air | asphere |
| 13 | 0.7136 | 0.182 | 1.496997 / 81.61 | element 7 |
| 14 | -2.4934 | 0.0373 | 1.903658 / 31.31 | element 8 |
| 15 | 1.7027 | 0.0375 | air |  |
| 16 | 2.2109 | 0.1181 | 1.59319 / 67.9 | element 9 |
| 17 | -1.2592 | d17 | air | asphere |
| 18 | -1.1103 | 0.091 | 1.58913 / 61.22 | element 10, asphere |
| 19 | 12.1359 | d19 | air | asphere |
| 20 | 2.7306 | 0.1006 | 1.59319 / 67.9 | element 11 |
| 21 | 6.068 | d21 | air |  |
| 22 | infinity | 0.0425 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.091 | air |  |
| 24 | infinity | 0.0425 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.0303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.7944E-01 | -1.4666E+00 | 1.8528E+00 | -1.3866E+00 |
| 7 | 0 | 4.3981E-01 | -1.3992E+00 | 1.1351E+00 | 0 |
| 11 | 0 | 5.1446E-01 | 7.1881E-01 | -1.1913E+00 | 1.0246E+01 |
| 12 | 0 | 6.7035E-01 | 2.8314E-01 | 0 | 0 |
| 17 | 0 | 7.1443E-01 | 8.8606E-01 | 0 | 0 |
| 18 | 0 | 5.1113E+00 | -3.0659E+01 | 1.299E+02 | -3.1106E+02 |
| 19 | 0 | 4.8193E+00 | -2.3742E+01 | 8.5698E+01 | -1.6826E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.12379 | mm | 0.0085 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 3.30461 | mm | 0.0132 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 3.33461). The
  patent means something else, or the number was misread.

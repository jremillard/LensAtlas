# Zoom lens for a digital still camera, 5.12-15.36 mm, f/2.72-4.81, table 14

- lens: US6925253B2/table-14
- source: US6925253B2
- example: Table 14 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 15.36
- f_number: 2.72 to 4.81
- half_field_deg: 32.74 to 11.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 9 elements and 3 aspheric surfaces. The focal length is 5.12 to 15.36
mm at f/2.72 to 4.81, with a half field of 32.74 to 11.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.72 | 32.74 | 18.499 | 3.411 | 1.808 | 1.926262 |
| 2 | 8.868 | 3.48 | 19.97 | 7.977 | 8.059 | 1.808 | 1.91816 |
| 3 | 15.36 | 4.81 | 11.78 | 1.893 | 16.078 | 1.808 | 1.934112 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.215 | 1.024 | 1.7725 / 49.6 | element 1 |
| 2 | 5.875 | 2.195 | air |  |
| 3 | 39.59 | 1.05 | 1.60602 / 57.8 | element 2 |
| 4 | 8.509 | 2.423 | air | asphere |
| 5 | 13.275 | 1.92 | 1.74077 / 27.8 | element 3 |
| 6 | 56.498 | d6 | air |  |
| 7 | infinity | 0.896 | air | stop |
| 8 | 7.399 | 2.176 | 1.60602 / 57.8 | element 4, asphere |
| 9 | infinity | 1.168 | air |  |
| 10 | 11.355 | 1.92 | 1.6968 / 55.5 | element 5 |
| 11 | -89.845 | 0.896 | 1.80518 / 25.5 | element 6 |
| 12 | 6.983 | 0.479 | air |  |
| 13 | 19.623 | 2.048 | 1.60602 / 57.8 | element 7 |
| 14 | 1279.999 | d14 | air | asphere |
| 15 | 33.561 | 1.536 | 1.5168 / 64.2 | element 8 |
| 16 | -33.561 | d16 | air |  |
| 17 | infinity | 3.37 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.465564 | -3.51504E-04 | -5.53578E-06 | 7.4415E-08 | -7.19935E-09 |
| 8 | -0.0637138 | -1.45258E-04 | -2.69365E-06 | 1.33203E-07 | -6.58408E-09 |
| 14 | 0 | 7.49376E-04 | 1.30216E-05 | 2.17091E-06 | -7.28146E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | Table 14 in text.md |
| f_2 | focal length | position 2 | 8.868 | mm | 0.0355 | printed | Table 14 in text.md |
| f_3 | focal length | position 3 | 15.36 | mm | 0.0614 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `D` (A4) of surface 8 is printed as +0.000145258 and was read as negative, as in all other
  embodiments: with + the rays at the edge of the full aperture miss the focus by several
  millimeters at the long end, with - they meet.
- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- `F` (A8) of surface 8 is printed as -1.33203e-7 and was read as positive: the spot of light on
  the axis then shrinks from 29, 46 and 68 to 7, 1 and 6 micrometers at the three positions, and as
  much over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.

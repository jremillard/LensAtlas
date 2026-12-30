# Zoom lens for a digital still camera, 5.299-15.931 mm, f/2.72-4.8, table 26

- lens: US6925253B2/table-26
- source: US6925253B2
- example: Table 26 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.299 to 15.931
- f_number: 2.72 to 4.8
- half_field_deg: 31.93 to 11.37
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 10 elements and 3 aspheric surfaces. The focal length is 5.299 to
15.931 mm at f/2.72 to 4.8, with a half field of 31.93 to 11.37 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.299 | 2.72 | 31.93 | 19.243 | 3.898 | 1 | 2.519825 |
| 2 | 9.192 | 3.47 | 19.35 | 7.539 | 8.712 | 1 | 2.519938 |
| 3 | 15.931 | 4.8 | 11.37 | 0.8 | 17.046 | 1 | 2.519624 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.701 | 1.2 | 1.66549 / 55.4 | element 1 |
| 2 | 6.435 | 2.415 | air | asphere |
| 3 | 432.478 | 1.15 | 1.755 / 52.3 | element 2 |
| 4 | 19.593 | 2.643 | air |  |
| 5 | 15.29 | 2.146 | 1.74077 / 27.8 | element 3 |
| 6 | 51.063 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 7.968 | 2.2 | 1.66549 / 55.4 | element 4, asphere |
| 9 | infinity | 0.729 | air |  |
| 10 | 10.478 | 2.2 | 1.6968 / 55.5 | element 5 |
| 11 | 50.596 | 0.98 | 1.80518 / 25.5 | element 6 |
| 12 | 5.509 | 0.972 | air |  |
| 13 | 22.296 | 2 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -66.133 | d14 | air |  |
| 15 | 24.264 | 0.6 | 1.69895 / 30.1 | element 8 |
| 16 | 12.584 | 1.9 | 1.6968 / 55.5 | element 9 |
| 17 | -53.311 | d17 | air |  |
| 18 | infinity | 2.22 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.349956 | -2.06432E-05 | -2.74808E-06 | 1.3043E-07 | -3.07567E-09 |
| 8 | -0.139879 | -1.32646E-04 | 4.01355E-06 | -6.81505E-07 | 3.01305E-08 |
| 13 | 0 | -2.91528E-04 | -9.51726E-06 | -8.38223E-07 | 4.94365E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.299 | mm | 0.0212 | printed | Table 26 in text.md |
| f_2 | focal length | position 2 | 9.192 | mm | 0.0368 | printed | Table 26 in text.md |
| f_3 | focal length | position 3 | 15.931 | mm | 0.0637 | printed | Table 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `D` (A4) of surface 8 is printed as +0.000132646 and was read as negative, as in all other
  embodiments: with + the rays at the edge of the full aperture miss the focus by several
  millimeters at the long end, with - they meet.
- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

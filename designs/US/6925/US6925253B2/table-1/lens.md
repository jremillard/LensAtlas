# Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.76-4.85, table 1

- lens: US6925253B2/table-1
- source: US6925253B2
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 15.9
- f_number: 2.76 to 4.85
- half_field_deg: 31.93 to 11.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 9 elements and 3 aspheric surfaces. The focal length is 5.3 to 15.9
mm at f/2.76 to 4.85, with a half field of 31.93 to 11.4 degrees. The table gives 3 positions.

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
| 1 | 5.3 | 2.76 | 31.93 | 17.139 | 4.768 | 1.4 | 2.437374 |
| 2 | 9.18 | 3.5 | 19.42 | 6.924 | 9.701 | 1.455 | 2.419825 |
| 3 | 15.9 | 4.85 | 11.4 | 1.036 | 18.306 | 1.497 | 2.407509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.64 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 5.698 | 2.136 | air |  |
| 3 | 29.254 | 1.06 | 1.60602 / 57.8 | element 2 |
| 4 | 8.171 | 2.102 | air | asphere |
| 5 | 12.952 | 2 | 1.74077 / 27.8 | element 3 |
| 6 | 66.291 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.269 | 2 | 1.60602 / 57.8 | element 4, asphere |
| 9 | infinity | 1.355 | air |  |
| 10 | 9.932 | 2.204 | 1.6968 / 55.5 | element 5 |
| 11 | 51.28 | 0.91 | 1.80518 / 25.5 | element 6 |
| 12 | 5.653 | 1 | air |  |
| 13 | 16.39 | 1.7 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -30.168 | d14 | air |  |
| 15 | 19.235 | 1.56 | 1.5168 / 64.2 | element 8 |
| 16 | -152.973 | d16 | air |  |
| 17 | infinity | 2.26 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.527532 | -3.8883E-04 | -9.97691E-06 | 1.91208E-07 | -1.143E-08 |
| 8 | -0.083655 | -1.46408E-04 | -8.93905E-07 | -1.30355E-07 | 3.91244E-09 |
| 13 | 0 | -6.85762E-05 | -6.24238E-06 | 1.67948E-07 | 3.2691E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 9.18 | mm | 0.0367 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 15.9 | mm | 0.0636 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.

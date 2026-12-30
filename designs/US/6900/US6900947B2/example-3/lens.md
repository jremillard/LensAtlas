# Zoom lens, 8 elements, 3.7 to 11 mm, f/2.8 to 4.71

- lens: US6900947B2/example-3
- source: US6900947B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 11
- f_number: 2.8 to 4.71
- half_field_deg: 33.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging lens device". It has 8 elements and 3
aspheric surfaces. The focal length is 3.7 to 11 mm at f/2.8 to 4.71, with a half field of 33.92
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.8 | 33.92 | 11.113 | 3.264 | 2.395 | 1.401038 |
| 2 | 6.4 | 3.46 | not given | 4.73 | 7.269 | 2.146 | 1.393555 |
| 3 | 11 | 4.71 | not given | 1.5 | 14.682 | 0.589 | 1.350306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.372 | 0.8 | 1.6935 / 53.2 | element 1 |
| 2 | 3.261 | 1.306 | air | asphere |
| 3 | 5.374 | 1.643 | 1.84666 / 23.78 | element 2 |
| 4 | 8.587 | d4 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 6.44 | 2.7 | 1.58313 / 59.46 | element 3, asphere |
| 7 | 21.791 | 0.992 | 1.8042 / 46.5 | element 4 |
| 8 | -17.258 | 0.8 | 1.84666 / 23.78 | element 5 |
| 9 | 9.052 | 0.461 | air |  |
| 10 | 32.852 | 1.185 | 1.8042 / 46.5 | element 6 |
| 11 | -8.295 | d11 | air |  |
| 12 | 8.698 | 1.151 | 1.5251 / 56.38 | element 7, asphere |
| 13 | 40.251 | d13 | air |  |
| 14 | infinity | 1.7 | 1.5168 / 64.2 | filter or cover glass, element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.8465 | 1.0709E-03 | 1.5594E-06 | 4.0992E-06 | -1.4072E-07 | 0 |
| 6 | -0.00361 | -1.0102E-03 | 1.3282E-04 | -6.1751E-05 | 8.9979E-06 | 0 |
| 12 | -0.81426 | -2.2753E-04 | 2.2152E-05 | -2.0494E-06 | -2.4795E-07 | 3.1566E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.0148 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 6.4 | mm | 0.0256 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.044 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is printed for the short end only, in the table of the condition values.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.

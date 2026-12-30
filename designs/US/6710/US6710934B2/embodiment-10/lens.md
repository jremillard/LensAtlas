# Zoom lens, 7 elements, 7.81 to 22.33 mm, f/2.83 to 5.11

- lens: US6710934B2/embodiment-10
- source: US6710934B2
- example: Tenth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.81 to 22.33
- f_number: 2.83 to 5.11
- half_field_deg: 30.74 to 11.34
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 7.81 to 22.33 mm at f/2.83 to 5.11, with a
half field of 30.74 to 11.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.81 | 2.83 | 30.74 | 17.525 | 8.08 | 2.558 | 1.409936 |
| 2 | 14.79 | 3.9 | 16.975 | 6.166 | 16.365 | 2.257 | 1.409907 |
| 3 | 22.33 | 5.11 | 11.34 | 2.127 | 25.262 | 1.405 | 1.408975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117 | 1.35 | 1.8043 / 40.9 | element 1 |
| 2 | 6.43 | 2.38 | air | asphere |
| 3 | 11.9 | 2.19 | 1.847 / 23.8 | element 2 |
| 4 | 38.65 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 9.315 | 3.1 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -17.27 | 0.64 | air |  |
| 8 | 13.767 | 2.15 | 1.835 / 43 | element 4 |
| 9 | -6.843 | 0.6 | 1.6727 / 32.2 | element 5 |
| 10 | 5.212 | d10 | air |  |
| 11 | 16.389 | 2.12 | 1.5145 / 63.1 | element 6 |
| 12 | -56.428 | d12 | air | asphere |
| 13 | infinity | 3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.693073 | -1.96889E-05 | 2.12599E-06 | -8.92076E-08 | 1.04081E-09 |
| 6 | -3.423521 | -5.06532E-06 | -7.98962E-06 | -1.31727E-07 | 1.53389E-09 |
| 12 | -371.401149 | -2.13806E-04 | 5.03883E-06 | -1.12616E-07 | 1.25043E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.81 | mm | 0.0312 | printed | Tenth embodiment in text.md |
| f_2 | focal length | position 2 | 14.79 | mm | 0.0592 | printed | Tenth embodiment in text.md |
| f_3 | focal length | position 3 | 22.33 | mm | 0.0893 | printed | Tenth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 7 elements, 7.73 to 19.64 mm, f/2.81 to 4.38

- lens: US5260834A/example-1
- source: US5260834A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 19.64
- f_number: 2.81 to 4.38
- half_field_deg: 22.2 to 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small zoom lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 7.73 to 19.64 mm at f/2.81 to 4.38, with a half field
of 22.2 to 8.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.81 | 22.2 | 0.763 | 6.167 | 4.725 | 2.481 | 1.296698 |
| 2 | 12.32 | 3.28 | 14.3 | 4.276 | 2.654 | 3.282 | 3.923 | 1.297281 |
| 3 | 19.64 | 4.38 | 8.8 | 6.13 | 0.8 | 0.8 | 6.406 | 1.296229 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3944 | 0.8788 | 1.84666 / 23.78 | element 1 |
| 2 | 10.3662 | 0.6339 | air |  |
| 3 | 23.4331 | 2.3028 | 1.6968 / 56.49 | element 2 |
| 4 | -18.469 | d4 | air |  |
| 5 | -11.0045 | 0.7798 | 1.6968 / 56.49 | element 3 |
| 6 | 6.5858 | 0.0314 | air |  |
| 7 | 5.9201 | 1.4682 | 1.84666 / 23.78 | element 4 |
| 8 | 11.3887 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.1881 | 2.904 | 1.6935 / 53.23 | element 5, asphere |
| 11 | -18.824 | 0.9166 | air |  |
| 12 | 17.0971 | 0.6983 | 1.84666 / 23.78 | element 6 |
| 13 | 4.0378 | 1.3416 | air |  |
| 14 | 5.6898 | 1.7345 | 1.6935 / 53.23 | element 7, asphere |
| 15 | 14.6742 | d15 | air |  |
| 16 | infinity | 1.2 | 1.51633 / 64.15 | filter or cover plate |
| 17 | infinity | 3.3 | 1.54771 / 62.83 | filter or cover plate |
| 18 | infinity | 0.375 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -8.1725E-04 | -2.598E-05 | -5.8984E-07 |
| 14 | 0 | -8.8306E-04 | -2.3644E-05 | 2.0302E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 19.64 | mm | 0.0786 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

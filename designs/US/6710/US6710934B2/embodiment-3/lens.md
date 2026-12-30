# Zoom lens, 7 elements, 5.91 to 17.11 mm, f/2.84 to 4.97

- lens: US6710934B2/embodiment-3
- source: US6710934B2
- example: Third embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.11
- f_number: 2.84 to 4.97
- half_field_deg: 30.265 to 10.905
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 3 aspheric surfaces. The focal length is 5.91 to 17.11 mm at f/2.84 to 4.97, with a
half field of 30.265 to 10.905 degrees. The table gives 3 positions.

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
| 1 | 5.91 | 2.84 | 30.265 | 16.3 | 5.222 | 2.691 | 1.707176 |
| 2 | 11.51 | 3.9 | 16.075 | 6.01 | 11.777 | 2.691 | 1.704335 |
| 3 | 17.11 | 4.97 | 10.905 | 2.452 | 18.338 | 2.691 | 1.699521 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 1.3 | 1.751 / 45.4 | element 1 |
| 2 | 5.063 | 1.66 | air | asphere |
| 3 | 8.74 | 2.09 | 1.785 / 25.7 | element 2 |
| 4 | 27.755 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | 8.283 | 2.7 | 1.515 / 63.1 | element 3, asphere |
| 7 | -14.699 | 0.1 | air |  |
| 8 | 11.28 | 1.95 | 1.804 / 46.5 | element 4 |
| 9 | -5.377 | 0.6 | 1.648 / 33.8 | element 5 |
| 10 | 4.457 | d10 | air |  |
| 11 | 37.5 | 1.74 | 1.515 / 63.1 | element 6 |
| 12 | -16.768 | d12 | air | asphere |
| 13 | infinity | 2.35 | 1.517 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.697695 | 1.04106E-05 | 2.70822E-06 | -1.37393E-07 | 1.33649E-09 |
| 6 | -3.016323 | -2.27999E-04 | -2.57731E-05 | 6.33424E-07 | -7.03879E-08 |
| 12 | -35.579202 | -7.25275E-04 | 2.99853E-05 | -7.06392E-07 | 4.67696E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | Third embodiment in text.md |
| f_2 | focal length | position 2 | 11.51 | mm | 0.046 | printed | Third embodiment in text.md |
| f_3 | focal length | position 3 | 17.11 | mm | 0.0684 | printed | Third embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: A4 of surface 12 is printed as -0.725275-03, read as -0.725275E-03.
- The table was read by an AI from the text of the patent and traced before it was taken.

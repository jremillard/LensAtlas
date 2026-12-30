# Zoom lens, 9 elements, 4.1334 to 11.8989 mm, f/2.8582 to 4.1904

- lens: US6995922B2/embodiment-9
- source: US6995922B2
- example: Numerical data 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1334 to 11.8989
- f_number: 2.8582 to 4.1904
- half_field_deg: 34.7 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 7 aspheric surfaces. The focal length is 4.1334 to 11.8989
mm at f/2.8582 to 4.1904, with a half field of 34.7 to 12.5 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.13341 | 2.8582 | 34.7 | 1.00056 | 8.37987 | 4.98567 | 1.27783 | 1.19857 | 0.89975 |
| 2 | 7.00171 | 3.5563 | 20.4 | 4.56699 | 4.80614 | 2.71479 | 3.57887 | 1.19668 | 0.87083 |
| 3 | 11.89892 | 4.1904 | 12.5 | 8.48067 | 0.89962 | 0.9993 | 5.26459 | 1.19838 | 0.89958 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.7157 | 9 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 10.5728 | 2.6 | 1.8061 / 40.92 | asphere |
| 4 | -34.008 | d4 | air |  |
| 5 | -24.029 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 5.1842 | 0.6 | air | asphere |
| 7 | 5.8548 | 1.8 | 1.84666 / 23.78 |  |
| 8 | 11.8374 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 13.7347 | 5.3762 | 1.7432 / 49.34 | asphere |
| 11 | -7.8051 | 0.15 | air | asphere |
| 12 | 7.2012 | 2.4994 | 1.58913 / 61.14 |  |
| 13 | -15.3665 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 3.7167 | d14 | air |  |
| 15 | 5.5508 | 1.8 | 1.48749 / 70.23 |  |
| 16 | 9.352 | d16 | air |  |
| 17 | 8.2297 | 1.8 | 1.58423 / 30.49 | asphere |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 9.6662E-04 | -1.0249E-05 | 1.0646E-07 | 0 |
| 3 | 0 | 0 | -4.4695E-04 | 1.3112E-06 | 5.2291E-09 | 0 |
| 5 | 0 | 0 | 2.2884E-04 | 4.8469E-06 | -5.9453E-07 | 0 |
| 6 | 0 | 0 | 3.2939E-05 | 5.5346E-05 | -4.4739E-06 | 0 |
| 10 | 0 | 0 | -8.4805E-04 | -2.7838E-05 | -4.4218E-06 | 0 |
| 11 | 0 | 0 | -1.5902E-04 | -1.8104E-05 | -5.793E-07 | 0 |
| 17 | 0 | 0 | -1.4952E-04 | 3.7214E-05 | -2.5629E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.13341 | mm | 0.0165 | printed | zoom data of numerical data 9 in text.md |
| f_2 | focal length | position 2 | 7.00171 | mm | 0.028 | printed | zoom data of numerical data 9 in text.md |
| f_3 | focal length | position 3 | 11.89892 | mm | 0.0476 | printed | zoom data of numerical data 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 7 elements, 2.5 to 7.3 mm, f/2.37 to 4.1

- lens: US6721106B2/example-7
- source: US6721106B2
- example: Example 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.5 to 7.3
- f_number: 2.37 to 4.1
- half_field_deg: 36.45 to 13.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 7 elements and 4
aspheric surfaces. The focal length is 2.5 to 7.3 mm at f/2.37 to 4.1, with a half field of 36.45 to
13.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 2.5 | 2.37 | 36.45 | 3.085 | 9.655 | 1.576 | 1.203836 |
| 2 | 4.8 | 3.33 | 20.2 | 5.394 | 3.023 | 5.899 | 1.202413 |
| 3 | 7.3 | 4.1 | 13.35 | 3.085 | 1.879 | 9.351 | 1.20193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.241 | 0.8 | 1.7545 / 51.57 | element 1 |
| 2 | 5.499 | d2 | air |  |
| 3 | 23.072 | 1 | 1.5251 / 56.38 | element 2, asphere |
| 4 | 3.156 | 1.39 | air | asphere |
| 5 | 5.079 | 1.653 | 1.84666 / 23.82 | element 3 |
| 6 | 7.886 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 4.268 | 3.824 | 1.73299 / 52.32 | element 4 |
| 9 | -5.71 | 0.01 | 1.514 / 42.83 | element 5 |
| 10 | -5.71 | 0.75 | 1.84666 / 23.82 | element 6 |
| 11 | 27.698 | d11 | air | asphere |
| 12 | -12.089 | 2.546 | 1.5251 / 56.38 | element 7 |
| 13 | -4.51 | 0.5 | air | asphere |
| 14 | infinity | 3.4 | 1.5168 / 64.2 | filter |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.1334E-03 | 8.339E-05 | -2.4186E-05 |
| 4 | 0 | -1.4398E-03 | -6.803E-05 | -4.9071E-05 |
| 11 | 0 | 4.3753E-03 | 2.3651E-04 | 4.7406E-05 |
| 13 | 0 | 3.5646E-03 | -4.2883E-05 | 1.4875E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5 | mm | 0.044 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 4.8 | mm | 0.027 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 7.3 | mm | 0.0292 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length at the short end, 2.5 mm, is rounded; the table gives 2.54 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 11 elements, 6 to 48.007 mm, f/2.2 to 3.07

- lens: US6229962B1/embodiment-6
- source: US6229962B1
- example: Sixth Embodiment in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 48.007
- f_number: 2.2 to 3.07
- half_field_deg: 35.4 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 11 elements and 2 aspheric surfaces. The focal length is 6 to 48.007 mm at f/2.2 to 3.07, with a
half field of 35.4 to 4.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.2 | 35.4 | 1 | 17.96 | 5.12 | 18.52 |
| 2 | 21.996 | 2.87 | not given | 17.02 | 2.2 | 2.23 | 28.78 |
| 3 | 48.007 | 3.07 | 4.8 | 31.31 | 2 | 1 | 27.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.643 | 2.73 | 1.80518 / 25.42 | element 1 |
| 2 | 34.6 | 9 | 1.60311 / 60.64 | element 2 |
| 3 | -808.428 | 0.1 | air |  |
| 4 | 36.558 | 5 | 1.834 / 37.16 | element 3 |
| 5 | 129.624 | d5 | air |  |
| 6 | 42.204 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 8.933 | 6.3 | air |  |
| 8 | -34.748 | 1 | 1.816 / 46.62 | element 5 |
| 9 | 40.499 | 0.1 | air |  |
| 10 | 16.062 | 4.8 | 1.84666 / 23.78 | element 6 |
| 11 | -24.973 | 0.5 | air |  |
| 12 | -19 | 1.5 | 1.7725 / 49.6 | element 7 |
| 13 | 27.778 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -14.539 | 1 | 1.84666 / 23.78 | element 8 |
| 16 | -27.909 | d16 | air |  |
| 17 | 18.068 | 4.38 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -21.242 | 7.25 | air | asphere |
| 19 | 32.463 | 1 | 1.84666 / 23.78 | element 10 |
| 20 | 13.389 | 5 | 1.60311 / 60.64 | element 11 |
| 21 | -21.641 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 3.6431E-05 | 2.17056E-06 | -3.36174E-08 | 8.9287E-10 |
| 18 | 0 | 1.52562E-04 | 2.4734E-06 | -3.58281E-08 | 1.13356E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Sixth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 18.52 | mm | 0.036 | printed | Sixth Embodiment in text.md |
| f_2 | focal length | position 2 | 21.996 | mm | 0.088 | printed | Sixth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.78 | mm | 0.131976 | printed | Sixth Embodiment in text.md |
| f_3 | focal length | position 3 | 48.007 | mm | 0.192 | printed | Sixth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 27.21 | mm | 0.288042 | printed | Sixth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 13 is printed 29.778 and taken as 27.778. With it the three focal
  lengths and the three image distances agree with the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.

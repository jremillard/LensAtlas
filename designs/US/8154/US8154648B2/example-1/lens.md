# Zoom lens, 8 elements, 4.63 to 22.16 mm, f/2.86 to 6

- lens: US8154648B2/example-1
- source: US8154648B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 22.16
- f_number: 2.86 to 6
- half_field_deg: 46.075 to 9.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.63 to 22.16 mm at
f/2.86 to 6, with a half field of 46.075 to 9.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.86 | 46.075 | 16.21 | 2.9 | 3.03 |
| 2 | 11.55 | 4.91 | 18.04 | 4.56 | 10.89 | 1.95 |
| 3 | 22.16 | 6 | 9.41 | 0.2 | 20.93 | 2.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.643 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.135 | 1.68 | air | asphere |
| 3 | 10.167 | 1.8 | 2.00178 / 19.3 | element 2 |
| 4 | 22.997 | d4 | air |  |
| 5 | 4.84 | 1.8 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 11.243 | 0.1 | air | asphere |
| 7 | 6.567 | 1.2 | 1.883 / 40.76 | element 4 |
| 8 | 16.755 | 0.6 | 1.92286 / 20.88 | element 5 |
| 9 | 4.166 | 0.5 | air |  |
| 10 | 10.589 | 1 | 1.6727 / 32.1 | element 6 |
| 11 | -23.507 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -16.664 | 1.7 | 1.55332 / 71.68 | element 7, asphere |
| 14 | -7.149 | d14 | air | asphere |
| 15 | -9.621 | 0.85 | 1.5254 / 56.25 | element 8, asphere |
| 16 | -17.144 | 0.3 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.57128E-04 | -6.63505E-06 | 2.50508E-08 | 3.08729E-10 |
| 2 | 0 | -5.36474E-07 | -8.93302E-06 | -1.17768E-07 | -9.55808E-09 |
| 5 | 0 | -8.47352E-05 | 3.01885E-06 | 2.88087E-06 | 0 |
| 6 | 0 | 8.80509E-04 | 5.47311E-05 | 2.98587E-07 | 4.79526E-07 |
| 13 | 0 | -1.00016E-03 | -8.62351E-05 | 8.9071E-06 | -8.22775E-08 |
| 14 | 0 | -2.69125E-04 | -7.45922E-05 | 4.54677E-06 | 6.88885E-08 |
| 15 | 0 | 5.28228E-04 | -1.24484E-04 | 5.0756E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.55 | mm | 0.0462 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 22.16 | mm | 0.0886 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 1 is printed as "A=-6.63505e-06", without its number.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.

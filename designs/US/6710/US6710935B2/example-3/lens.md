# Compact camera zoom lens, 39-116 mm, example 3

- lens: US6710935B2/example-3
- source: US6710935B2
- example: Example 3 in text.md
- type: compact camera zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.999 to 116.06
- f_number: 5.86 to 12.6
- half_field_deg: 28.3 to 10.2
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by Olympus Corporation from the patent "Zoom optical system and camera
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 38.999 to 116.06 mm
at f/5.86 to 12.6, with a half field of 28.3 to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.999 | 5.86 | 28.3 | 2.81 | 11.53 | 9 |
| 2 | 66.098 | 9.23 | 17.5 | 5.28 | 6.68 | 26.19 |
| 3 | 116.06 | 12.6 | 10.2 | 12.41 | 1.72 | 50.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.227 | 3.4 | 1.497 / 81.54 | element 1 |
| 2 | -47.795 | 1 | 1.84666 / 23.78 | element 2 |
| 3 | -80.596 | d3 | air |  |
| 4 | -13.656 | 1 | 1.801 / 34.97 | element 3 |
| 5 | 20.703 | 0.2 | air |  |
| 6 | 13.538 | 3.91 | 1.59551 / 39.24 | element 4 |
| 7 | -6.863 | 1 | 1.788 / 47.37 | element 5 |
| 8 | -28.708 | 0.2 | air |  |
| 9 | 119.619 | 2.35 | 1.58313 / 59.38 | element 6, asphere |
| 10 | -10.036 | 0.8 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -136.118 | 2.5 | 1.58423 / 30.49 | element 7, asphere |
| 13 | -129.956 | 5.26 | air | asphere |
| 14 | -8.5 | 1.5 | 1.7725 / 49.6 | element 8 |
| 15 | -25.666 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.65473E-05 | -7.74791E-06 | 1.54979E-06 | -9.43699E-08 | 2.48942E-09 |
| 10 | 0 | 1.36199E-04 | -4.33299E-06 | 1.19885E-06 | -7.70464E-08 | 2.11848E-09 |
| 12 | 0 | 6.9181E-05 | -1.15107E-06 | 1.55775E-07 | -3.20323E-09 | 2.52034E-11 |
| 13 | 0 | -5.70368E-05 | -1.62907E-06 | 7.6639E-08 | -1.182E-09 | 8.00923E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.999 | mm | 0.156 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9 | mm | 0.233994 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 66.098 | mm | 0.264 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.19 | mm | 0.396588 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 116.06 | mm | 0.464 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.27 | mm | 0.69636 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

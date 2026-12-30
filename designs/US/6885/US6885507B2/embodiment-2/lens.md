# Compact camera zoom lens with switching groups, 25-97 mm, embodiment 2

- lens: US6885507B2/embodiment-2
- source: US6885507B2
- example: Embodiment 2, table 2 in text.md
- type: compact camera zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 24.84 to 97
- f_number: 5.3 to 11.8
- half_field_deg: 41.8 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera zoom lens by PENTAX Corporation from the patent "Zoom lens system which covers a
wide angle range". It has 6 elements and 3 aspheric surfaces. The focal length is 24.84 to 97 mm at
f/5.3 to 11.8, with a half field of 41.8 to 12.5 degrees. The table gives 4 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 24.84 | 5.3 | 41.8 | 2.3 | 9.77 | 8 |
| 2 | 50 | 8.1 | 23.9 | 2.3 | 3.36 | 34.84 |
| 3 | 70 | 10.5 | 17 | 0.3 | 4.24 | 44.92 |
| 4 | 97 | 11.8 | 12.5 | 0.3 | 2.76 | 69.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.902 | 1 | 1.72916 / 54.7 | element 1 |
| 2 | -80.558 | d2 | air |  |
| 3 | 17.73 | 3.3 | 1.58144 / 40.7 | element 2 |
| 4 | -10.462 | 1 | 1.84666 / 23.9 | element 3 |
| 5 | -34.053 | 0.1 | air |  |
| 6 | 52.116 | 2.5 | 1.6935 / 53.2 | element 4 |
| 7 | -14.943 | d7 | air | stop, asphere |
| 8 | -42.648 | 2.5 | 1.80518 / 25.4 | element 5, asphere |
| 9 | -21.025 | 3.27 | air | asphere |
| 10 | -9.2 | 1.4 | 1.7725 / 49.6 | element 6 |
| 11 | -136.558 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 1.0648E-04 | 8.258E-07 | -9.001E-09 |
| 8 | 0 | 6.5203E-05 | 3.0381E-06 | -1.3148E-08 |
| 9 | 0 | 9.5206E-06 | 2.4029E-06 | -5.016E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.84 | mm | 0.0994 | printed | Embodiment 2, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8 | mm | 0.4 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.84 | mm | 0.4 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 2, table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.92 | mm | 0.4 | printed | Embodiment 2, table 2 in text.md |
| f_4 | focal length | position 4 | 97 | mm | 0.388 | printed | Embodiment 2, table 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 69.38 | mm | 0.4 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sign of `A8` of surface 7 is printed as + (0.90010 x 10^-8) and was read as -. With + the rays
  at the edge of the full aperture go astray at the long focal length (error 29 mm); with - they
  behave as in the other embodiments.
- The stop is 0.40 mm behind surface 7.
- Between 50 and 70 mm the first two lens groups move closer together.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Wide-angle camera lens, 8 elements, 23.46 mm, f/1.84 to 1.99

- lens: US9541742B2/embodiment-3
- source: US9541742B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.46
- f_number: 1.84 to 1.99
- half_field_deg: 31.28 to 28.92
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Samsung from the patent "Wide-angle lens system and imaging apparatus
employing the same". It has 8 elements with 4 aspheric surfaces. The focal length is 23.46 mm at
f/1.84 to 1.99, with a half field of 31.28 to 28.92 degrees. The middle group moves for focusing.
The table gives three object distances: infinity, one fortieth of life size, and 0.12 times life
size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 23.46 | 1.84 | 31.28 | infinity | 4.75 | 7.45 |
| 2 | not given | 1.87 | 30.85 | 945.45 | 4.4 | 7.79 |
| 3 | not given | 1.99 | 28.92 | 204.15 | 2.93 | 9.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.81 | 1 | 1.49817 / 80.49 |  |
| 2 | 10.53 | 1.69 | air |  |
| 3 | 16.84 | 3.25 | 1.91077 / 35.24 |  |
| 4 | 149.63 | 1.05 | 1.84666 / 23.78 |  |
| 5 | 19.8 | 1.05 | air |  |
| 6 | infinity | 1.5 | air |  |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 14.98 | 3.81 | 1.85066 / 40.43 | asphere |
| 10 | -58.26 | 1.86 | air | asphere |
| 11 | -16.58 | 0.72 | 1.84666 / 23.78 |  |
| 12 | 25.78 | 1.02 | air |  |
| 13 | 29.16 | 4 | 1.85066 / 40.43 | asphere |
| 14 | -19.06 | d14 | air | asphere |
| 15 | -9.73 | 0.85 | 1.65009 / 34.2 |  |
| 16 | -41.57 | 0.04 | air |  |
| 17 | 59.28 | 3.69 | 1.91082 / 35.25 |  |
| 18 | -69.72 | 6.191 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.3617 | -1.8533E-05 | -3.9985E-07 | 1.6558E-09 | 0 |
| 10 | -7 | -3.1571E-05 | 2.9602E-08 | -7.4996E-09 | 1.137E-10 |
| 13 | 3 | 3.889E-05 | 1.6281E-07 | 1.4935E-08 | -3.9853E-11 |
| 14 | -0.95932 | 9.7353E-05 | 7.4096E-07 | 1.1742E-08 | 2.0747E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.46 | mm | 0.09384 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 14.24 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

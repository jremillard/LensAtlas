# Wide-angle camera lens, 8 elements, 23.46 mm, f/1.86 to 2.04

- lens: US9541742B2/embodiment-2
- source: US9541742B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.46
- f_number: 1.86 to 2.04
- half_field_deg: 31.68 to 28.78
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Samsung from the patent "Wide-angle lens system and imaging apparatus
employing the same". It has 8 elements with 4 aspheric surfaces. The focal length is 23.46 mm at
f/1.86 to 2.04, with a half field of 31.68 to 28.78 degrees. The middle group moves for focusing.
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
| 1 | 23.46 | 1.86 | 31.68 | infinity | 3.03 | 8.01 |
| 2 | not given | 1.89 | 31.1 | 948.64 | 2.55 | 8.48 |
| 3 | not given | 2.04 | 28.78 | 208.18 | 0.65 | 10.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1 | 1.48749 / 70.44 |  |
| 2 | 12.07 | 0.8 | air |  |
| 3 | 14.61 | 3.79 | 1.91082 / 35.25 |  |
| 4 | -179.46 | 0.39 | air |  |
| 5 | -106.39 | 0.85 | 1.92286 / 20.88 |  |
| 6 | 31.3 | 2.12 | air |  |
| 7 | infinity | 0.25 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 13.97 | 3.1 | 1.85066 / 40.43 | asphere |
| 10 | 121.99 | 3.48 | air | asphere |
| 11 | -10.89 | 1.3 | 1.84666 / 23.78 |  |
| 12 | 58.49 | 0.15 | air |  |
| 13 | 39.05 | 3.9 | 1.85066 / 40.43 | asphere |
| 14 | -12.78 | d14 | air | asphere |
| 15 | -17.91 | 0.85 | 1.48749 / 70.44 |  |
| 16 | 179.57 | 0.04 | air |  |
| 17 | 37.37 | 3.3 | 1.91085 / 35.25 |  |
| 18 | 220.4 | 6.556 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 1.9855 | -4.535E-05 | 2.3147E-07 | -9.0042E-09 | 0 |
| 10 | 5 | -9.8425E-06 | 1.5288E-06 | -2.8052E-08 | 2.9026E-10 |
| 13 | -3.3073 | -5.2843E-05 | 6.5667E-07 | 2.0693E-08 | -7.2772E-11 |
| 14 | -2.6206 | -6.8685E-05 | 7.5201E-07 | 6.9097E-09 | 4.1232E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.46 | mm | 0.09384 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 14.47 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

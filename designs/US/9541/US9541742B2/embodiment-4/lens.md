# Wide-angle camera lens, 7 elements, 24.33 mm, f/2.02 to 2.19

- lens: US9541742B2/embodiment-4
- source: US9541742B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.33
- f_number: 2.02 to 2.19
- half_field_deg: 30.87 to 28.48
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Samsung from the patent "Wide-angle lens system and imaging apparatus
employing the same". It has 7 elements with 3 aspheric surfaces. The focal length is 24.33 mm at
f/2.02 to 2.19, with a half field of 30.87 to 28.48 degrees. The middle group moves for focusing.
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
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d13 |
|---|---|---|---|---|---|---|
| 1 | 24.33 | 2.02 | 30.87 | infinity | 2.78 | 6.59 |
| 2 | not given | 2.05 | 30.38 | 982.17 | 2.42 | 6.99 |
| 3 | not given | 2.19 | 28.48 | 213.68 | 1 | 8.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1 | 1.5712 / 39.85 |  |
| 2 | 11.17 | 1.06 | air |  |
| 3 | 15.46 | 2.48 | 1.91082 / 35.25 |  |
| 4 | 41.34 | 0.87 | air |  |
| 5 | infinity | 0.12 | air |  |
| 6 | infinity | 1.73 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 11.57 | 4.67 | 1.49993 / 75.89 | asphere |
| 9 | -31.26 | 4.11 | air | asphere |
| 10 | -11.88 | 1 | 1.71 / 27.91 |  |
| 11 | 39.44 | 0.13 | air |  |
| 12 | 50.76 | 3.51 | 1.85066 / 40.4 |  |
| 13 | -13.89 | d13 | air | asphere |
| 14 | -10.74 | 1 | 1.56837 / 40.54 |  |
| 15 | 592.02 | 0.15 | air |  |
| 16 | 42.31 | 3.94 | 1.91082 / 35.25 |  |
| 17 | -100.74 | 7.218 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.34033 | -3.2822E-05 | 3.4148E-07 | -1.0565E-08 | 7.9646E-11 |
| 9 | -1 | -1.6365E-05 | 4.7412E-07 | -1.6193E-08 | 1.8827E-10 |
| 13 | -0.47399 | 4.2321E-05 | 1.1385E-06 | -2.0732E-08 | 3.6466E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.33 | mm | 0.09732 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 14.53 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

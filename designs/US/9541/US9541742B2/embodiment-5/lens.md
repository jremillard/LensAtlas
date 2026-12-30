# Wide-angle camera lens, 8 elements, 23.46 mm, f/1.48 to 1.59

- lens: US9541742B2/embodiment-5
- source: US9541742B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.46
- f_number: 1.48 to 1.59
- half_field_deg: 32.46 to 30.61
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Samsung from the patent "Wide-angle lens system and imaging apparatus
employing the same". It has 8 elements with 5 aspheric surfaces. The focal length is 23.46 mm at
f/1.48 to 1.59, with a half field of 32.46 to 30.61 degrees. The middle group moves for focusing.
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
| 1 | 23.46 | 1.48 | 32.46 | infinity | 2.23 | 8.94 |
| 2 | not given | 1.49 | 32.09 | 943.45 | 1.93 | 9.24 |
| 3 | not given | 1.59 | 30.61 | 201.59 | 0.78 | 10.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.89 | 1 | 1.48749 / 70.44 |  |
| 2 | 18.04 | 2.49 | air |  |
| 3 | 22.97 | 4.5 | 1.87955 / 37.1 | asphere |
| 4 | -35.38 | 2.51 | air |  |
| 5 | -86.62 | 1.12 | 1.94595 / 17.98 |  |
| 6 | 51.78 | 2.2 | air |  |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 16.1 | 3.1 | 1.85066 / 40.4 | asphere |
| 10 | 31.8 | 2.19 | air | asphere |
| 11 | -425 | 0.72 | 1.92286 / 20.88 |  |
| 12 | 23.3 | 0.49 | air |  |
| 13 | 23.1 | 3.9 | 1.85066 / 40.4 | asphere |
| 14 | -25.3 | d14 | air | asphere |
| 15 | -10.5 | 0.85 | 1.48749 / 70.44 |  |
| 16 | 158.8 | 0.41 | air |  |
| 17 | -20604.7 | 3.8 | 1.91082 / 35.25 |  |
| 18 | -29.2 | 5.514 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.2636 | -3.18E-05 | -1.05E-07 | 4.24E-11 | 0 |
| 9 | 0.42656 | -7.85E-05 | 4.8E-07 | -8.49E-09 | 0 |
| 10 | -8.0202 | -1.04E-04 | 1.39E-06 | -2.31E-08 | 1.1E-10 |
| 13 | -4.4725 | -6.08E-05 | 8.25E-07 | -1.37E-08 | 2.2E-11 |
| 14 | -0.0853 | -1.14E-05 | 1.79E-07 | -2.56E-09 | -5.37E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.46 | mm | 0.2346 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of some faces are printed with one decimal only; the calculated focal length is 0.6 %
  off.
- The patent prints an image height of 14.96 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

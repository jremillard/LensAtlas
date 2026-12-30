# Phone lens, 6 elements, 1.3495 mm, f/2.8

- lens: US9927597B2/embodiment-4
- source: US9927597B2
- example: Embodiment 4, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3495
- f_number: 2.8
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.3495 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7361 | 0.2372 | 1.546 / 56.093 | asphere |
| 2 | 3.0957 | 0.1573 | air | asphere |
| 3 | 2.3547 | 0.2437 | 1.646 / 23.517 | asphere |
| 4 | -29.4371 | 0.2641 | air | asphere |
| 5 | infinity | -0.0364 | air | stop |
| 6 | 1.7218 | 0.4963 | 1.546 / 56.093 | asphere |
| 7 | -0.8807 | 0.0301 | air | asphere |
| 8 | -3.728 | 0.2436 | 1.646 / 23.517 | asphere |
| 9 | 1.7673 | 0.1615 | air | asphere |
| 10 | -2.0365 | 0.5945 | 1.546 / 56.093 | asphere |
| 11 | -0.5536 | 0.0915 | air | asphere |
| 12 | 1.1104 | 0.3085 | 1.546 / 56.093 | asphere |
| 13 | 0.4474 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.215 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -20.5778 | 1.449E-01 | -1.383E-01 | 1.236E-01 | -5.72E-02 |
| 2 | 0 | 3.9E-01 | -7.08E-01 | 4.942E-01 | 1.7795E+00 |
| 3 | -43.6643 | -1.427E-01 | -1.6768E+00 | 1.89E+00 | -3.1022E+00 |
| 4 | 0 | -2.91E-01 | -4.522E-01 | -4.0749E+00 | 2.15867E+01 |
| 6 | 9.4174 | -1.078E-01 | -2.5715E+00 | 1.07553E+01 | -7.43918E+01 |
| 7 | -4.9768 | -1.0748E+00 | -1.4022E+00 | 8.3297E+00 | -2.72625E+01 |
| 8 | 37.7309 | -1.1886E+00 | -3.4624E+00 | 1.33929E+01 | -1.71744E+01 |
| 9 | 2.0801 | -6.105E-01 | -5.799E-01 | 3.8843E+00 | -6.8727E+00 |
| 10 | -14.6766 | 2.191E-01 | -2.248E-01 | -4.944E-01 | 4.128E-01 |
| 11 | -0.7903 | 6.74E-01 | -1.0125E+00 | 1.3161E+00 | -3.817E-01 |
| 12 | -15.9941 | -2.793E-01 | 6.95E-02 | 6.56E-02 | -1.08E-02 |
| 13 | -3.7691 | -2.643E-01 | 2.409E-01 | -1.56E-01 | 5.74E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3495 | mm | 0.0054 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 156 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

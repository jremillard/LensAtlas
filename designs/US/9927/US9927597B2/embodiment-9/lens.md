# Phone lens, 6 elements, 1.3457 mm, f/2.4

- lens: US9927597B2/embodiment-9
- source: US9927597B2
- example: Embodiment 9, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3457
- f_number: 2.4
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.3457 mm at f/2.4.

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
- Half field: 69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.7887 | 0.22 | 1.546 / 56.093 | asphere |
| 2 | 2.7759 | 0.2097 | air | asphere |
| 3 | 3.214 | 0.23 | 1.546 / 56.093 | asphere |
| 4 | -4.5054 | 0.2882 | air | asphere |
| 5 | infinity | -0.0147 | air | stop |
| 6 | 2.8729 | 0.3639 | 1.546 / 56.093 | asphere |
| 7 | -1.0569 | 0.0306 | air | asphere |
| 8 | -12.2447 | 0.2 | 1.546 / 56.093 | asphere |
| 9 | 1.9365 | 0.1795 | air | asphere |
| 10 | -1.782 | 0.4401 | 1.546 / 56.093 | asphere |
| 11 | -0.5535 | 0.0342 | air | asphere |
| 12 | 1.041 | 0.3072 | 1.546 / 56.093 | asphere |
| 13 | 0.4406 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.3043 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -71.8375 | 1.463E-01 | -1.474E-01 | 1.26E-01 | -4.89E-02 |
| 2 | 0 | 4.212E-01 | -7.785E-01 | 2.985E-01 | 1.679E+00 |
| 3 | -121.0671 | -2.503E-01 | -1.8791E+00 | 1.7935E+00 | -2.4983E+00 |
| 4 | 0 | -4.184E-01 | -3.765E-01 | -4.1617E+00 | 2.11524E+01 |
| 6 | 8.0349 | -1.487E-01 | -2.6378E+00 | 1.1045E+01 | -8.72303E+01 |
| 7 | -5.9514 | -1.0143E+00 | -1.7942E+00 | 6.1175E+00 | -2.85796E+01 |
| 8 | 1.1476 | -1.1172E+00 | -3.2707E+00 | 1.47793E+01 | -1.59398E+01 |
| 9 | 0.9191 | -6.565E-01 | -6.668E-01 | 3.6968E+00 | -6.6846E+00 |
| 10 | -7.6207 | 2.199E-01 | -2.808E-01 | -6.346E-01 | 1.135E-01 |
| 11 | -0.8516 | 7.165E-01 | -8.6841E-01 | 1.4862E+00 | -2.551E-01 |
| 12 | -17.2936 | -4.021E-01 | 9.12E-02 | 9.07E-02 | -2.8E-03 |
| 13 | -4.1791 | -3.262E-01 | 2.779E-01 | -1.775E-01 | 5.97E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3457 | mm | 0.00538 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 138 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Camera lens, 17 elements, 34 mm, f/1.43

- lens: US11733499B2/example-2
- source: US11733499B2
- example: Example 2, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.43
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.43, with a half field of 32.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D8 | D12 | D18 | D22 | D34 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 9.592 | 1 | 1.805 | 2.259 | 1 |
| 2 | 175.07 | not given | 1.825 | 8.767 | 2.994 | 1.07 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 1.8 | 1.59319 / 67.9 | element 1 |
| 2 | 29.24499 | 13.13 | air |  |
| 3 | -37.2885 | 4.069 | 1.51823 / 58.8 | element 2 |
| 4 | -93.86687 | 0.2 | air |  |
| 5 | 642.57258 | 4.931 | 1.59319 / 67.9 | element 3 |
| 6 | -69.30966 | 0.2 | air |  |
| 7 | 95.77502 | 7.486 | 1.59319 / 67.9 | element 4 |
| 8 | -59.97313 | D8 | air |  |
| 9 | -54.97475 | 1.8 | 1.80301 / 25.5 | element 5 |
| 10 | -104.11669 | 0.2 | air | asphere |
| 11 | 69.48619 | 10.763 | 1.59349 / 67.0 | element 6 |
| 12 | -48.30276 | D12 | air |  |
| 13 | -57.29363 | 2.075 | 1.94594 / 18.0 | element 7 |
| 14 | -44.38968 | 1.8 | 1.73800 / 32.3 | element 8 |
| 15 | 9491.3811 | 1.515 | air |  |
| 16 | infinity | 3.617 | air | stop |
| 17 | -44.64528 | 1.8 | 1.69343 / 53.3 | element 9, asphere |
| 18 | 122.92211 | D18 | air |  |
| 19 | 165.32448 | 3.998 | 1.85108 / 40.1 | element 10 |
| 20 | -53.29124 | 0.2 | air | asphere |
| 21 | -82.65344 | 1.8 | 1.61266 / 44.5 | element 11 |
| 22 | 323.52744 | D22 | air |  |
| 23 | 167.52953 | 3.404 | 1.88300 / 40.7 | element 12 |
| 24 | -143.67029 | 0.2 | air |  |
| 25 | 39.56339 | 8.526 | 1.49782 / 82.6 | element 13 |
| 26 | -60.08036 | 0.2 | air |  |
| 27 | 29.78264 | 4.998 | 1.49782 / 82.6 | element 14 |
| 28 | 65.45522 | 1.8 | 1.75520 / 27.6 | element 15 |
| 29 | 22.67864 | 11.518 | air |  |
| 30 | -26.84232 | 1.8 | 1.84666 / 23.8 | element 16 |
| 31 | -63.50151 | 1.857 | 1.85108 / 40.1 | element 17 |
| 32 | -36.52497 | 12.095 | air | asphere |
| 33 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 34 | infinity | D34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.49384E-06 | 2.22548E-09 | -1.51167E-12 | 2.82373E-15 |
| 17 | 0 | 1.44522E-05 | 2.01672E-09 | -8.69052E-12 | 1.73809E-14 |
| 20 | 0 | 1.03005E-05 | 4.33301E-09 | -4.92005E-12 | 2.23459E-14 |
| 32 | 0 | 8.30658E-06 | 7.24869E-09 | 3.50531E-11 | 6.92136E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 2 in text.md |
| m_2 | magnification | position 2 | -0.1877 |  | 0.001 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 2.8 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

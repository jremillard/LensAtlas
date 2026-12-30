# Camera lens, 12 elements, 50.91 mm, f/1.43

- lens: US11733499B2/example-8
- source: US11733499B2
- example: Example 8, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 50.91
- f_number: 1.43
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 12 elements and four aspheric surfaces. The focal length
is 50.91 mm at f/1.43, with a half field of 22.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D4 | D10 | D12 | D24 |
|---|---|---|---|---|---|---|
| 1 | infinity | 50.91 | 1 | 1 | 10.802 | 1.001 |
| 2 | 289.75 | not given | 14.5 | 9.611 | 2.191 | 1.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.53128 | 2 | 1.80301 / 25.5 | element 1 |
| 2 | -111.79675 | 0.2 | air | asphere |
| 3 | 83.7371 | 12 | 1.59201 / 67.0 | element 2 |
| 4 | -49.7552 | D4 | air | asphere |
| 5 | -68.03249 | 1.8 | 1.73800 / 32.3 | element 3 |
| 6 | 1749.2894 | 2.677 | 1.94594 / 18.0 | element 4 |
| 7 | -155.93999 | 1.5 | air |  |
| 8 | infinity | 4.123 | air | stop |
| 9 | 71.59071 | 7.854 | 1.49710 / 81.5 | element 5 |
| 10 | -54.23941 | D10 | air | asphere |
| 11 | -219.41482 | 1.8 | 1.48749 / 70.3 | element 6 |
| 12 | 39.44184 | D12 | air |  |
| 13 | 47.97944 | 9.342 | 1.88300 / 40.7 | element 7 |
| 14 | -135.75041 | 0.2 | air |  |
| 15 | 545.97895 | 1.8 | 1.61266 / 44.5 | element 8 |
| 16 | 23.2874 | 0.2 | air |  |
| 17 | 23.74117 | 9.978 | 1.84850 / 43.8 | element 9 |
| 18 | -29.27432 | 1.8 | 1.73800 / 32.3 | element 10 |
| 19 | 26.87419 | 5.111 | air |  |
| 20 | -34.55237 | 1.8 | 1.84666 / 23.8 | element 11 |
| 21 | 406.87881 | 2.828 | 1.74310 / 49.4 | element 12 |
| 22 | -48.46023 | 13.455 | air | asphere |
| 23 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 24 | infinity | D24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.11319E-06 | 1.64862E-10 | 2.89903E-13 | 1.18346E-15 |
| 4 | 0 | -1.09516E-06 | 2.90379E-09 | -4.49476E-12 | 2.65768E-15 |
| 10 | 0 | 3.59763E-06 | -2.76589E-09 | 6.502E-12 | -5.25418E-15 |
| 22 | 0 | 1.20392E-05 | 9.97149E-09 | 5.72997E-11 | -1.32184E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.91 | mm | 0.05 | printed | table 8 in text.md |
| m_2 | magnification | position 2 | -0.1985 |  | 0.001 | printed | table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 4.3 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

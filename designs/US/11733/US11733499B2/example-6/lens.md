# Camera lens, 16 elements, 34 mm, f/1.43

- lens: US11733499B2/example-6
- source: US11733499B2
- example: Example 6, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.43
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.43, with a half field of 32.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D7 | D11 | D17 | D19 | D31 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 8.879 | 1 | 1.085 | 7.413 | 1 |
| 2 | 175.07 | not given | 4.001 | 5.878 | 5.047 | 3.451 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.45238 | 1.8 | 1.49700 / 81.6 | element 1 |
| 2 | 24.47498 | 14.265 | air |  |
| 3 | -78.28444 | 1.8 | 1.58144 / 41.0 | element 2 |
| 4 | 40.43394 | 4.166 | 1.94594 / 18.0 | element 3 |
| 5 | 71.96151 | 0.425 | air |  |
| 6 | 83.61518 | 7.612 | 1.88300 / 40.7 | element 4 |
| 7 | -69.65237 | D7 | air |  |
| 8 | -39.56659 | 1.8 | 1.80301 / 25.5 | element 5 |
| 9 | -90.71735 | 0.563 | air | asphere |
| 10 | 65.77353 | 9.415 | 1.59319 / 67.9 | element 6 |
| 11 | -45.93702 | D11 | air |  |
| 12 | -138.84305 | 4.771 | 1.49782 / 82.6 | element 7 |
| 13 | -45.83784 | 1.5 | air |  |
| 14 | infinity | 3.722 | air | stop |
| 15 | -59.21512 | 1.8 | 1.75520 / 27.6 | element 8 |
| 16 | 22.18297 | 11.699 | 1.85108 / 40.1 | element 9 |
| 17 | -46.92005 | D17 | air | asphere |
| 18 | -67.56515 | 1.8 | 1.58887 / 61.1 | element 10 |
| 19 | 38.75771 | D19 | air | asphere |
| 20 | 77.17615 | 3.123 | 1.59319 / 67.9 | element 11 |
| 21 | -218.81205 | 0.2 | air |  |
| 22 | 36.66031 | 8.301 | 1.59319 / 67.9 | element 12 |
| 23 | -49.60222 | 0.2 | air |  |
| 24 | -154.73327 | 3.307 | 1.94594 / 18.0 | element 13 |
| 25 | -45.87169 | 1.8 | 1.65412 / 39.7 | element 14 |
| 26 | 38.62341 | 5.378 | air |  |
| 27 | -61.17607 | 1.8 | 1.74310 / 49.4 | element 15, asphere |
| 28 | 672.86578 | 1.8 | 1.95375 / 32.3 | element 16 |
| 29 | -276.7108 | 11 | air |  |
| 30 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 31 | infinity | D31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 3.97662E-06 | 1.92523E-09 | 1.13694E-12 | 3.88285E-15 |
| 17 | 0 | 6.69227E-06 | 8.04126E-10 | 1.94276E-12 | 1.1193E-14 |
| 19 | 0 | -2.40528E-06 | 1.93829E-09 | -6.30888E-12 | 6.60932E-14 |
| 27 | 0 | -2.15339E-05 | -5.30707E-09 | -1.26032E-10 | 1.30698E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 6 in text.md |
| m_2 | magnification | position 2 | -0.1849 |  | 0.001 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 3 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

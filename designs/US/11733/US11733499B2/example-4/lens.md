# Camera lens, 16 elements, 34 mm, f/1.83

- lens: US11733499B2/example-4
- source: US11733499B2
- example: Example 4, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.83
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.83, with a half field of 32.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D8 | D12 | D21 | D23 | D33 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 14.584 | 1 | 1 | 5.876 | 1 |
| 2 | 150.04 | not given | 1.421 | 14.163 | 5.876 | 1 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.4519 | 1.8 | 1.60311 / 60.7 | element 1 |
| 2 | 24.1562 | 13.126 | air |  |
| 3 | -30.14784 | 2.556 | 1.84666 / 23.8 | element 2 |
| 4 | 411.13484 | 1.196 | air |  |
| 5 | -248.37149 | 6.178 | 1.84666 / 23.8 | element 3 |
| 6 | -41.3306 | 0.2 | air |  |
| 7 | 571.61851 | 6.861 | 1.77250 / 49.6 | element 4 |
| 8 | -46.37495 | D8 | air |  |
| 9 | -47.13156 | 2.2 | 1.84666 / 23.8 | element 5 |
| 10 | -69.78753 | 0.2 | air |  |
| 11 | 75.23248 | 8.76 | 1.48749 / 70.3 | element 6 |
| 12 | -66.21981 | D12 | air |  |
| 13 | -86.31055 | 3.444 | 1.49782 / 82.6 | element 7 |
| 14 | -41.95582 | 0.2 | air |  |
| 15 | -73.08198 | 1.8 | 1.77250 / 49.6 | element 8 |
| 16 | 95.40664 | 2.54 | air |  |
| 17 | infinity | 3.766 | air | stop |
| 18 | -44.98778 | 1.8 | 1.69343 / 53.3 | element 9 |
| 19 | 65.01667 | 0.2 | air | asphere |
| 20 | 59.01722 | 2.756 | 1.94594 / 18.0 | element 10 |
| 21 | 177.88174 | D21 | air |  |
| 22 | 47.31354 | 8.236 | 1.49710 / 81.5 | element 11 |
| 23 | -57.77206 | D23 | air | asphere |
| 24 | 29.89839 | 9.302 | 1.49782 / 82.6 | element 12 |
| 25 | -124.65747 | 0.2 | air |  |
| 26 | 94.01782 | 7.112 | 1.74310 / 49.4 | element 13, asphere |
| 27 | -31.94679 | 12 | 1.73800 / 32.3 | element 14 |
| 28 | 44.88495 | 4.885 | air |  |
| 29 | -29.01514 | 1.8 | 1.78472 / 25.6 | element 15 |
| 30 | -122.38369 | 2.072 | 1.74310 / 49.4 | element 16 |
| 31 | -37.12074 | 19.754 | air | asphere |
| 32 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 33 | infinity | D33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 5.84788E-07 | -4.70258E-10 | 1.13649E-11 | -1.79719E-14 |
| 23 | 0 | 1.61554E-06 | 5.75291E-09 | -1.09239E-11 | 1.27458E-14 |
| 26 | 0 | -5.24945E-06 | 2.78999E-09 | -3.58128E-12 | 2.34155E-15 |
| 31 | 0 | 1.59178E-05 | 1.96622E-08 | 1.10858E-10 | -1.08461E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 4 in text.md |
| m_2 | magnification | position 2 | -0.1927 |  | 0.001 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 1.2 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

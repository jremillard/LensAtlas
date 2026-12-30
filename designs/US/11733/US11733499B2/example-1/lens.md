# Camera lens, 17 elements, 34 mm, f/1.24

- lens: US11733499B2/example-1
- source: US11733499B2
- example: Example 1, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34
- f_number: 1.24
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 17 elements and four aspheric surfaces. The focal length
is 34 mm at f/1.24, with a half field of 31.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D8 | D10 | D19 | D22 | D34 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 34 | 7.443 | 3.24 | 1 | 6.611 | 1 |
| 2 | 149.97 | not given | 1 | 9.683 | 6.611 | 1 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.45289 | 1.8 | 1.65844 / 50.8 | element 1 |
| 2 | 31.79555 | 9.212 | air |  |
| 3 | -100.24254 | 1.8 | 1.80809 / 22.7 | element 2 |
| 4 | 77.0868 | 2.664 | air |  |
| 5 | -1470.3433 | 4.336 | 1.95375 / 32.3 | element 3 |
| 6 | -68.61232 | 0.2 | air |  |
| 7 | 278.33482 | 2.538 | 1.95375 / 32.3 | element 4 |
| 8 | -284.02217 | D8 | air |  |
| 9 | 72.82254 | 3.228 | 1.95375 / 32.3 | element 5 |
| 10 | 232.6387 | D10 | air |  |
| 11 | -201.1719 | 3.881 | 1.94594 / 18.0 | element 6 |
| 12 | -58.84216 | 0.2 | air |  |
| 13 | -79.55028 | 1.8 | 1.65412 / 39.7 | element 7 |
| 14 | 65.13432 | 4.225 | air |  |
| 15 | infinity | 5.772 | air | stop |
| 16 | -43.92965 | 1.8 | 1.85026 / 32.4 | element 8 |
| 17 | 696.99339 | 0.2 | air |  |
| 18 | 138.39305 | 1.8 | 1.49710 / 81.5 | element 9 |
| 19 | 136.03491 | D19 | air | asphere |
| 20 | 89.8329 | 12 | 1.75500 / 52.3 | element 10 |
| 21 | -53.66816 | 1.8 | 1.80301 / 25.5 | element 11 |
| 22 | -69.76741 | D22 | air | asphere |
| 23 | 41.08076 | 12 | 1.43385 / 95.2 | element 12 |
| 24 | -1829.4816 | 0.2 | air |  |
| 25 | 35.60849 | 12 | 1.43385 / 95.2 | element 13 |
| 26 | 335.7525 | 3.116 | air |  |
| 27 | 69.11358 | 8.917 | 1.74310 / 49.4 | element 14, asphere |
| 28 | -51.12506 | 1.8 | 1.75520 / 27.6 | element 15 |
| 29 | 35.57211 | 2.646 | air |  |
| 30 | 47.43881 | 4.336 | 1.76544 / 46.8 | element 16, asphere |
| 31 | 21.8849 | 12 | 1.59270 / 35.3 | element 17 |
| 32 | 86.38261 | 12.874 | air |  |
| 33 | infinity | 1.6 | 1.51680 / 64.1 | plate |
| 34 | infinity | D34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -4.21544E-06 | 3.77109E-09 | -1.73426E-12 | 1.76549E-16 |
| 22 | 0 | 1.55287E-06 | -1.51154E-10 | -6.16779E-14 | 1.65432E-16 |
| 27 | 0 | -2.88315E-06 | -6.70603E-09 | -1.14021E-12 | 5.52111E-15 |
| 30 | 0 | -1.09981E-05 | 2.21376E-10 | -1.96393E-11 | 7.87337E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34 | mm | 0.05 | printed | table 1 in text.md |
| m_2 | magnification | position 2 | -0.1744 |  | 0.001 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant for a formula with kappa in place of 1 + K. Here K is the
  printed number minus 1.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 5.3 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

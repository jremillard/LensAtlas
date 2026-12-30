# Wide-angle lens, 11 elements, 34.1413 mm, f/1.85683

- lens: US12298593B2/example-8
- source: US12298593B2
- example: Example 8, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 34.1413
- f_number: 1.85683
- half_field_deg: 32.5164
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon from a patent on optical systems with two focusing groups. It has 11
elements and 3 aspheric surfaces. The focal length is 34.1413 mm at f/1.85683, with a half field of
32.5164 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d12 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 34.1413 | infinity | 1.85683 | 32.5164 | 5.7439 | 4 | 9.1921 | 3.1853 |
| 2 | not given | 221.3238 | not given | not given | 2.0995 | 7.6445 | 6.0059 | 6.3715 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1384.5606 | 2.4 | 1.51823 / 58.82 | element 1 |
| 2 | 22.7521 | 19.5726 | air | asphere |
| 3 | -210.4727 | 2 | 1.60342 / 38.03 | element 2 |
| 4 | 34.8221 | 11.0013 | 1.83481 / 42.73 | element 3 |
| 5 | -98.9663 | 0.2 | air |  |
| 6 | 41.5127 | 8.8597 | 1.83481 / 42.73 | element 4 |
| 7 | -70.1358 | 1.6 | 1.64769 / 33.72 | element 5 |
| 8 | 41.7744 | d8 | air |  |
| 9 | 30.8554 | 5.2069 | 1.49782 / 82.57 | element 6 |
| 10 | -344.9897 | 1.2 | 1.6727 / 32.18 | element 7 |
| 11 | 59.437 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | -128.3993 | 1.8 | 1.83481 / 42.73 | element 8, asphere |
| 14 | 316.2495 | 1.393 | air |  |
| 15 | 98.6994 | 10.2289 | 1.49782 / 82.57 | element 9 |
| 16 | -18.9378 | d16 | air | asphere |
| 17 | -47.2364 | 3.0654 | 1.90265 / 35.72 | element 10 |
| 18 | -35.8672 | 5.9831 | air |  |
| 19 | -30.0877 | 1.4 | 1.688931 / 31.07 | element 11 |
| 20 | -1077.5863 | 14.3679 | air |  |
| 21 | infinity | 1.6 | 1.5168 / 64.13 | filter |
| 22 | infinity | 0.9778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 8.60806E-06 | -2.3385E-09 | 3.59347E-11 | -7.01381E-14 | 6.1254E-17 |
| 13 | -1 | -3.09776E-05 | -8.13151E-08 | -2.38297E-10 | 2.73111E-14 | -1.2604E-14 |
| 16 | 0 | 4.53043E-07 | -2.70015E-08 | 4.55831E-11 | -6.17207E-13 | 1.2765E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.1413 | mm | 0.137 | printed | lens table of Example 8 in text.md |
| m | magnification | position 2 | -0.1418 |  | 0.002 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

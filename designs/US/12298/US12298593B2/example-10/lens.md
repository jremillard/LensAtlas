# Wide-angle lens, 11 elements, 20.6 mm, f/1.85674

- lens: US12298593B2/example-10
- source: US12298593B2
- example: Example 10, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.6
- f_number: 1.85674
- half_field_deg: 47.8031
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon from a patent on optical systems with two focusing groups. It has 11
elements and 5 aspheric surfaces. The focal length is 20.6 mm at f/1.85674, with a half field of
47.8031 degrees.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d11 | d15 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.6 | infinity | 1.85674 | 47.8031 | 5.6564 | 4.243 | 8.5222 | 3.6864 |
| 2 | not given | 87.1901 | not given | not given | 2.5472 | 7.352 | 6.575 | 5.6336 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.7357 | 2.3 | 1.785897 / 43.93 | element 1 |
| 2 | 30.3881 | 7.381 | air |  |
| 3 | 55 | 2 | 1.658441 / 50.88 | element 2 |
| 4 | 18.9645 | 13.6074 | air | asphere |
| 5 | -171.0476 | 4.6738 | 1.785896 / 44.2 | element 3 |
| 6 | -49.1804 | 3.4817 | air |  |
| 7 | -43.6767 | 1.7001 | 1.60342 / 38.01 | element 4 |
| 8 | 37.404 | 8.0414 | 1.8515 / 40.78 | element 5 |
| 9 | -251.6551 | 4.7235 | air |  |
| 10 | 37.7511 | 6.3961 | 1.8515 / 40.78 | element 6 |
| 11 | -472.8256 | d11 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 56.1535 | 4.8469 | 1.49782 / 82.57 | element 7 |
| 14 | -61.5295 | 1.7129 | 1.80809 / 22.74 | element 8 |
| 15 | 251.7243 | d15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -60.523 | 1.2 | 1.860999 / 37.1 | element 9, asphere |
| 18 | -100.0047 | 1.393 | air | asphere |
| 19 | 59.4711 | 7.5979 | 1.49782 / 82.57 | element 10 |
| 20 | -16.5046 | d20 | air |  |
| 21 | -554.5946 | 1.3092 | 1.740769 / 27.79 | element 11, asphere |
| 22 | 32.1694 | 17.9272 | air | asphere |
| 23 | infinity | 1.6 | 1.5168 / 64.13 | filter |
| 24 | infinity | 0.9825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 9.44198E-06 | -7.85173E-10 | 1.82058E-11 | -5.42737E-14 | 5.3658E-17 |
| 17 | 0 | -3.05779E-05 | -1.19989E-07 | -2.2647E-09 | 4.74211E-12 | -3.2614E-16 |
| 18 | 0 | 1.85793E-05 | 6.97129E-09 | -1.71822E-09 | 6.73792E-12 | 2.7686E-14 |
| 21 | 0 | -2.3543E-05 | -5.88083E-08 | 1.25271E-09 | -1.14966E-11 | 2.6434E-14 |
| 22 | 0 | -1.41315E-05 | -1.06653E-07 | 1.37968E-09 | -9.70244E-12 | 2.257E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Example 10 in text.md |
| m | magnification | position 2 | -0.1881 |  | 0.002 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.

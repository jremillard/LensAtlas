# Zoom lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/example-2
- source: US9488812B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and 16 aspheric surfaces. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 |
|---|---|---|---|---|---|---|
| 1 | -4.063 | 2.8 | 35 | 0.6455099 | 4.241146 | 0.8440608 |
| 2 | not given | not given | not given | 0.2657847 | 2.1822547 | 3.2828722 |
| 3 | not given | not given | not given | 0.5489867 | 0.5402629 | 4.6416292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.330586 | air |  |
| 3 | infinity | 0.0999981 | air | stop |
| 4 | 4.7924242 | 1.1967433 | 1.497 / 81.61 | element 1, asphere |
| 5 | -1.013965 | 1.7822256 | 1.56883 / 56.04 | element 2 |
| 6 | -2.0859 | d6 | air | asphere |
| 7 | 22.0437595 | 2.3410094 | 1.84666 / 23.78 | element 3, asphere |
| 8 | -8.996822 | 1.0534341 | air | asphere |
| 9 | -0.9485915 | 1.5898679 | 1.6968 / 55.46 | element 4, asphere |
| 10 | -1.3216959 | 0.3701573 | air | asphere |
| 11 | -5.5587778 | 3.7374191 | 1.713 / 53.94 | element 5, asphere |
| 12 | -8.3626145 | d12 | air | asphere |
| 13 | 2.792356 | 2.1533553 | 1.497 / 81.61 | element 6, asphere |
| 14 | -2.0953558 | 0.1026413 | air | asphere |
| 15 | 3.5431426 | 0.50001 | 1.70154 / 41.15 | element 7, asphere |
| 16 | 1.7026495 | 0.954751 | air | asphere |
| 17 | -0.8004187 | 0.5014478 | 1.84666 / 23.78 | element 8, asphere |
| 18 | -1.6741317 | 0.1064285 | air | asphere |
| 19 | 1.326102 | 2.1648015 | 1.713 / 53.94 | element 9, asphere |
| 20 | 1.8840294 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.8992454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 5.86E+00 | -1.59E-02 | 2.33E-02 | -4.54E-02 | 3.87E-02 | 4.66E-03 | -5.08E-03 |
| 6 | -4.37E+00 | -5.46E-02 | 2.46E-02 | -1.17E-02 | 3.39E-03 | -5.29E-04 | 3.46E-05 |
| 7 | 2.33E+00 | -2.75E-03 | 6.95E-03 | -3.62E-03 | 1.16E-03 | -1.87E-04 | 1.11E-05 |
| 8 | 4.92E+00 | -1.13E-02 | -3.32E-03 | 1.47E-03 | 1.55E-04 | 2.68E-05 | 9.25E-07 |
| 9 | -6.25E+00 | -1.60E-01 | 3.50E-02 | 6.39E-03 | -3.40E-03 | 4.85E-04 | -2.49E-05 |
| 10 | -7.42E-01 | 4.56E-02 | -1.43E-02 | 4.75E-03 | -5.13E-04 | 1.99E-05 | -6.77E-07 |
| 11 | -4.96E+00 | 5.29E-02 | -9.21E-03 | 5.97E-04 | 4.20E-05 | -7.27E-06 | 2.25E-07 |
| 12 | 3.22E-01 | -2.41E-03 | 1.38E-03 | -3.86E-04 | 5.96E-05 | -4.22E-06 | 1.48E-07 |
| 13 | 7.71E-01 | -9.56E-03 | -3.66E-03 | -4.60E-04 | -1.74E-04 | -3.24E-05 | -1.32E-06 |
| 14 | -5.61E+00 | -2.38E-02 | 2.09E-03 | 9.00E-06 | -5.99E-04 | 1.92E-04 | -1.78E-05 |
| 15 | 3.23E+00 | -1.02E-01 | -1.47E-03 | -3.23E-03 | 6.35E-03 | -2.22E-03 | 2.09E-04 |
| 16 | -3.21E-01 | -1.74E-01 | 2.72E-02 | -2.11E-02 | 1.21E-02 | -3.18E-03 | 3.19E-04 |
| 17 | -4.03E+00 | -2.20E-02 | 8.19E-02 | -8.15E-02 | 3.86E-02 | -9.28E-03 | 8.87E-04 |
| 18 | -5.26E+00 | -2.75E-02 | 4.79E-02 | -1.96E-02 | 7.19E-03 | -1.60E-03 | 1.16E-04 |
| 19 | -5.80E+00 | 2.64E-05 | -2.21E-03 | -7.48E-04 | 5.03E-04 | -8.98E-05 | 4.32E-06 |
| 20 | -4.56E+00 | 1.08E-03 | -1.99E-03 | 2.98E-04 | -4.02E-05 | 1.87E-06 | -1.25E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.063 | mm | 0.0163 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal lengths of the positions M and T are not printed; the zoom ratio is 2.8.

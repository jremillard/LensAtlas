# Camera lens, 15 elements, 51.6 mm, f/0.98

- lens: US12025779B2/example-4
- source: US12025779B2
- example: Example 4, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 51.6
- f_number: 0.98
- half_field_deg: 23.24
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 15 elements and three aspheric surfaces. The focal
length is 51.6 mm at f/0.98, with a half field of 23.24 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.24 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D21 |
|---|---|---|---|
| 1 | infinity | 51.6 | 2.72 |
| 2 | 338.6 | not given | 18.14 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 321.297 | 2.2 | 1.743531 / 49.46 | element 1 |
| 2 | 141.1 | 0.2 | air | asphere |
| 3 | 81.476 | 7.45 | 2.000690 / 25.46 | element 2 |
| 4 | -533.967 | 2 | 1.575010 / 41.51 | element 3 |
| 5 | 41.89 | 23.21 | air |  |
| 6 | 114.722 | 10 | 1.755000 / 52.34 | element 4 |
| 7 | -102.377 | 0.2 | air |  |
| 8 | 363.127 | 10 | 1.433848 / 95.23 | element 5 |
| 9 | -63.288 | 0.2 | air |  |
| 10 | -81.853 | 2 | 1.728250 / 28.38 | element 6 |
| 11 | 40.229 | 10 | 1.497820 / 82.57 | element 7 |
| 12 | 387.084 | 2.07 | air |  |
| 13 | infinity | 7.39 | air | stop |
| 14 | -57.411 | 1.8 | 1.698950 / 30.13 | element 8 |
| 15 | 288.324 | 10 | 1.816000 / 46.59 | element 9 |
| 16 | -54.15 | 0.2 | air |  |
| 17 | 72.17 | 3.37 | 1.883000 / 40.66 | element 10, asphere |
| 18 | 153.608 | 0.2 | air |  |
| 19 | 74.349 | 9.64 | 2.000690 / 25.46 | element 11 |
| 20 | -82.672 | 1.8 | 1.688930 / 31.16 | element 12 |
| 21 | 36.393 | D21 | air |  |
| 22 | 45.019 | 10.76 | 1.816000 / 46.59 | element 13 |
| 23 | -93.154 | 1.8 | 1.647690 / 33.73 | element 14 |
| 24 | 34.053 | 2.68 | air |  |
| 25 | 47.42 | 5.62 | 1.851350 / 40.10 | element 15 |
| 26 | 48.72 | 15 | air | asphere |
| 27 | infinity | 1.5 | 1.516800 / 64.14 | plate |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.16114E-06 | 2.95643E-10 | -6.37189E-14 | 1.41668E-16 | 0 | 0 |
| 17 | 0 | -6.16353E-07 | -4.48845E-11 | -3.85019E-13 | 2.55435E-16 | 0 | 0 |
| 26 | 0 | 3.59886E-06 | -1.74814E-08 | 1.46565E-10 | -5.81529E-13 | 1.2194E-15 | -1.0211E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.6 | mm | 0.1 | printed | table 4 in text.md |
| m_2 | magnification | position 2 | -0.159 |  | 0.001 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of the near setting is not printed. 338.6 mm in front of surface 1 is
  calculated from the printed magnification -0.159; with it the image falls 0.022 mm from its
  printed place.
- The table of the distances names the changing space D20. It is the one after surface 21.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 3 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

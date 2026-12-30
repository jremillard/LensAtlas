# Camera lens, 16 elements, 58.93 mm, f/0.98

- lens: US12025779B2/example-2
- source: US12025779B2
- example: Example 2, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 58.93
- f_number: 0.98
- half_field_deg: 20.195
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 16 elements and three aspheric surfaces. The focal
length is 58.93 mm at f/0.98, with a half field of 20.195 degrees. The table gives 2 positions.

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
- Half field: 20.195 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D20 |
|---|---|---|---|
| 1 | infinity | 58.93 | 2.7 |
| 2 | 322.2 | not given | 20.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.843 | 8.88 | 1.902650 / 35.77 | element 1, asphere |
| 2 | -1742.595 | 2.8 | 1.552981 / 55.07 | element 2 |
| 3 | 44.232 | 17.7 | air |  |
| 4 | -63.458 | 4.49 | 1.612660 / 44.46 | element 3 |
| 5 | 160.451 | 12 | 1.593190 / 67.90 | element 4 |
| 6 | -77.097 | 0.4 | air |  |
| 7 | 80.675 | 12 | 1.848500 / 43.79 | element 5 |
| 8 | -225.566 | 0.4 | air |  |
| 9 | 77.209 | 12 | 1.593190 / 67.90 | element 6 |
| 10 | -117.176 | 2.8 | 1.737999 / 32.33 | element 7 |
| 11 | 53.947 | 7.63 | air |  |
| 12 | infinity | 5.6 | air | stop |
| 13 | -84 | 2.2 | 1.720467 / 34.71 | element 8 |
| 14 | 41.872 | 11.15 | 1.497820 / 82.57 | element 9 |
| 15 | -285.714 | 0.2 | air |  |
| 16 | 73.142 | 10.14 | 1.883000 / 40.69 | element 10 |
| 17 | -93.038 | 0.2 | air |  |
| 18 | 165.947 | 6.59 | 1.953750 / 32.33 | element 11, asphere |
| 19 | -83.716 | 1.8 | 1.672999 / 38.26 | element 12 |
| 20 | 55.556 | D20 | air |  |
| 21 | 71.429 | 6.52 | 1.883000 / 40.69 | element 13 |
| 22 | -112.325 | 1.8 | 1.698950 / 30.13 | element 14 |
| 23 | 46.1 | 0.89 | air |  |
| 24 | 55.249 | 9.74 | 1.883000 / 40.69 | element 15 |
| 25 | -250.769 | 2.97 | 1.765538 / 46.75 | element 16 |
| 26 | 53.058 | 14.52 | air | asphere |
| 27 | infinity | 1.6 | 1.516800 / 64.14 | plate |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.12694E-07 | -5.48964E-11 | -1.79711E-14 | -1.73223E-18 | 0 | 0 |
| 18 | 0 | -1.26938E-06 | -4.97145E-10 | 2.93406E-13 | -1.78209E-16 | 0 | 0 |
| 26 | 0 | 2.60259E-06 | -6.63089E-09 | 6.98584E-11 | -2.75672E-13 | 5.7414E-16 | -4.5078E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 58.93 | mm | 0.1 | printed | table 2 in text.md |
| m_2 | magnification | position 2 | -0.188 |  | 0.001 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of the near setting is not printed. 322.2 mm in front of surface 1 is
  calculated from the printed magnification -0.188; with it the image falls 0.017 mm from its
  printed place.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 2.5 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

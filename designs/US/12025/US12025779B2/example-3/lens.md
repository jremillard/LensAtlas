# Camera lens, 19 elements, 56.61 mm, f/0.87

- lens: US12025779B2/example-3
- source: US12025779B2
- example: Example 3, in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 56.61
- f_number: 0.87
- half_field_deg: 21.38
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by NIKON CORPORATION from the patent "Optical system, optical equipment, and
manufacturing method for optical system". It has 19 elements and three aspheric surfaces. The focal
length is 56.61 mm at f/0.87, with a half field of 21.38 degrees. The table gives 2 positions.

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
- Half field: 21.38 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D23 |
|---|---|---|---|
| 1 | infinity | 56.61 | 2.36 |
| 2 | 293.8 | not given | 24.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.899 | 9.54 | 1.953750 / 32.33 | element 1, asphere |
| 2 | -137.785 | 1.8 | 1.612660 / 44.46 | element 2 |
| 3 | 57.357 | 17.16 | air |  |
| 4 | -61.4 | 9.43 | 1.755200 / 27.57 | element 3 |
| 5 | 3320.945 | 12 | 1.883000 / 40.69 | element 4 |
| 6 | -79.44 | 0.2 | air |  |
| 7 | 86.368 | 9.31 | 1.922860 / 20.88 | element 5 |
| 8 | 282.614 | 2.62 | air |  |
| 9 | 164.628 | 8.52 | 1.883000 / 40.69 | element 6 |
| 10 | -433.246 | 0.2 | air |  |
| 11 | 178.385 | 12 | 1.593190 / 67.90 | element 7 |
| 12 | -109.726 | 1.8 | 1.755200 / 27.57 | element 8 |
| 13 | 58.133 | 3.31 | air |  |
| 14 | 91.87 | 12 | 1.497820 / 82.57 | element 9 |
| 15 | -98.193 | 1.8 | 1.755200 / 27.57 | element 10 |
| 16 | 906.006 | 1.5 | air |  |
| 17 | infinity | 4.71 | air | stop |
| 18 | -172.2 | 1.8 | 1.755200 / 27.57 | element 11 |
| 19 | 46.351 | 12 | 1.497820 / 82.57 | element 12 |
| 20 | 405.68 | 0.2 | air |  |
| 21 | 82.227 | 11.14 | 1.755000 / 52.34 | element 13 |
| 22 | -138.448 | 0.2 | air |  |
| 23 | 87.956 | 7.41 | 1.922860 / 20.88 | element 14, asphere |
| 24 | -256.167 | 0.2 | air |  |
| 25 | 225.911 | 1.8 | 1.672999 / 38.26 | element 15 |
| 26 | 46.387 | D23 | air |  |
| 27 | 49.877 | 7.98 | 1.883000 / 40.69 | element 16 |
| 28 | -185.543 | 1.8 | 1.698950 / 30.13 | element 17 |
| 29 | 37.894 | 1.69 | air |  |
| 30 | 52.649 | 7.35 | 1.883000 / 40.69 | element 18 |
| 31 | -136.958 | 5.47 | 1.806100 / 40.97 | element 19 |
| 32 | 47.095 | 13.12 | air | asphere |
| 33 | infinity | 1.6 | 1.516800 / 64.14 | plate |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.46166E-07 | -5.12059E-11 | -5.73749E-16 | -7.59667E-19 | 0 | 0 |
| 23 | 0 | -6.70053E-07 | -1.40564E-10 | -2.88155E-14 | 5.19675E-17 | 0 | 0 |
| 32 | 0 | 2.53486E-06 | -6.25069E-09 | 5.60707E-11 | -1.82993E-13 | 3.2869E-16 | -2.0645E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.61 | mm | 0.1 | printed | table 3 in text.md |
| m_2 | magnification | position 2 | -0.199 |  | 0.001 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of the near setting is not printed. 293.8 mm in front of surface 1 is
  calculated from the printed magnification -0.199; with it the image falls 0.039 mm from its
  printed place.
- The table of the distances names the changing space D20. It is the one after surface 23.
- Rays were traced with all terms at the printed place of the image: at full opening the blur on the
  axis is 5.9 micrometers, refocused by at most 0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

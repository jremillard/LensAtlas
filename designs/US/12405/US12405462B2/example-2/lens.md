# Camera lens, 15 elements, 51.27 mm, f/1.25

- lens: US12405462B2/example-2
- source: US12405462B2
- example: Example 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.27
- f_number: 1.25
- half_field_deg: 22.88
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on optical systems. It has 15 elements and 3 aspheric surfaces.
The focal length is 51.27 mm at f/1.25, with a half field of 22.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.092 | 9.7 | 1.804 / 46.6 | element 1, asphere |
| 2 | -61.222 | 1.64 | 1.68893 / 31.1 | element 2 |
| 3 | 50.501 | 0.2 | air |  |
| 4 | 40.811 | 7.14 | 2.001 / 29.1 | element 3 |
| 5 | infinity | 0.55 | air |  |
| 6 | 106.027 | 1.65 | 1.65412 / 39.7 | element 4 |
| 7 | 25.011 | 7.46 | air |  |
| 8 | -108.216 | 1.34 | 1.66565 / 35.6 | element 5 |
| 9 | 35.371 | 6.51 | 1.95375 / 32.3 | element 6 |
| 10 | 484.039 | 2.77 | air |  |
| 11 | infinity | 2.58 | air |  |
| 12 | 1074.745 | 8.1 | 1.497 / 81.5 | element 7 |
| 13 | -21.33 | 1.29 | 1.78 / 35 | element 8 |
| 14 | 228.057 | 0.44 | air |  |
| 15 | 92.121 | 7.61 | 1.76385 / 48.5 | element 9 |
| 16 | -32.596 | 1.28 | 1.66565 / 35.6 | element 10 |
| 17 | 109.379 | 2.12 | air |  |
| 18 | 165.663 | 5.93 | 1.883 / 40.8 | element 11, asphere |
| 19 | -42.129 | 2.89 | air |  |
| 20 | 54.758 | 9.04 | 1.883 / 40.8 | element 12 |
| 21 | -59.689 | 1.54 | 1.60342 / 38 | element 13 |
| 22 | 39.726 | 6.97 | air |  |
| 23 | -61.882 | 1.21 | 1.673 / 38.3 | element 14 |
| 24 | 50.828 | 5.52 | 1.804 / 46.6 | element 15 |
| 25 | -309.051 | 12.28 | air | asphere |
| 26 | infinity | 2 | 1.51633 / 64.1 | filter |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.5772E-06 | -9.66433E-10 | 1.71066E-12 | -3.11338E-15 | 2.36827E-18 |
| 18 | 0 | -1.95287E-06 | 3.66252E-09 | -1.79752E-11 | 4.68833E-14 | -4.81628E-17 |
| 25 | 0 | 3.34452E-06 | 3.06239E-09 | -1.4671E-13 | 4.38814E-15 | 1.50462E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.27 | mm | 0.205 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

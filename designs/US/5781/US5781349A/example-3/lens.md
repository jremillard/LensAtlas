# Projection lens, 14 elements, 141.96 to 173.19 mm, f/4 to 4.5

- lens: US5781349A/example-3
- source: US5781349A
- example: Example 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 141.96 to 173.19
- f_number: 4 to 4.5
- half_field_deg: 30.2 to 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2
aspheric surfaces. The focal length is 141.96 to 173.19 mm at f/4 to 4.5, with a half field of 30.2
to 25.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d29 | d30 |
|---|---|---|---|---|---|---|
| 1 | 141.96 | 4 | 30.2 | 68.12 | 0 | 352.8234 |
| 2 | 157.57 | not given | not given | 55.62 | 26.78 | 352.8128 |
| 3 | 173.19 | 4.5 | 25.5 | 45.37 | 53.56 | 352.8113 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.69 | 6.8 | 1.62299 / 58.2 | element 1 |
| 2 | 79.92 | 15.24 | air |  |
| 3 | 171.74 | 14.53 | 1.51633 / 64.2 | element 2 |
| 4 | -934.47 | 0.4 | air |  |
| 5 | 126.47 | 5.1 | 1.60311 / 60.7 | element 3, asphere |
| 6 | 62.81 | 49.35 | air |  |
| 7 | 83.12 | 3.6 | 1.7725 / 49.6 | element 4 |
| 8 | 66.06 | 14.23 | air |  |
| 9 | -90.81 | 3.5 | 1.7725 / 49.6 | element 5 |
| 10 | 827.34 | 0.2 | air |  |
| 11 | 166.18 | 9.76 | 1.6727 / 32.1 | element 6 |
| 12 | -156.38 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 765.37 | 9.72 | 1.51823 / 59 | element 7 |
| 15 | -161.69 | 9.37 | air |  |
| 16 | -84.25 | 4.4 | 1.7725 / 49.6 | element 8 |
| 17 | -125.28 | 13.05 | air |  |
| 18 | 249.53 | 13.53 | 1.51823 / 59 | element 9 |
| 19 | -165.04 | 37.33 | air |  |
| 20 | -194.33 | 4.6 | 1.7725 / 49.6 | element 10 |
| 21 | 162.9 | 2.57 | air |  |
| 22 | 156.16 | 14.04 | 1.497 / 81.6 | element 11 |
| 23 | -189.05 | 0.2 | air |  |
| 24 | -3750.64 | 4.7 | 1.834 / 37.2 | element 12 |
| 25 | 220.84 | 1.07 | air |  |
| 26 | 275.71 | 11.76 | 1.497 / 81.6 | element 13 |
| 27 | -200.72 | 0.2 | air |  |
| 28 | -1000.88 | 10.31 | 1.48749 / 70.2 | element 14 |
| 29 | -150 | d29 | air | asphere |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 2.554 | 7.65E-08 | -2.919E-11 | 9.951E-15 | -7.035E-19 | -1.578E-22 |
| 29 | -0.3734 | 2.91E-08 | -3.501E-12 | 3.573E-15 | -7.709E-19 | 5.46E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 141.96 | mm | 0.568 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 157.57 | mm | 0.63 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 173.19 | mm | 0.693 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the surfaces from the screen. The table is for a screen at infinity. The last
  surface is a fixed stop; the space in front of it changes in zooming and the image keeps its
  distance from it.
- The printed condition values -f1/fw = 0.720, f2/fw = 1.235 and bfw/fw = 2.485 follow from the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Zoom lens, 5 elements, 29 to 96.5 mm, f/6 to 8.5

- lens: US5715096A/example-3
- source: US5715096A
- example: Example 3 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 96.5
- f_number: 6 to 8.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 5 elements and 5 aspheric
surfaces. The focal length is 29 to 96.5 mm at f/6 to 8.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 29 | 6 | not given | 2.6 | 13.614 | 6.217 |
| 2 | 69.5 | 7.5 | not given | 10.518 | 4.042 | 40.142 |
| 3 | 96.5 | 8.5 | not given | 13.366 | 1.864 | 60.731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.924 | 3.8 | 1.623 / 60.6 | element 1, asphere |
| 2 | -28.636 | 0.88 | air |  |
| 3 | -36.907 | 1.24 | 1.728 / 38.3 | element 2, asphere |
| 4 | 39.334 | 2.12 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -9.1672 | 1.52 | 1.748 / 45 | element 3 |
| 7 | -14.3339 | 0.42 | air | asphere |
| 8 | 43.866 | 4.14 | 1.591 / 61.5 | element 4 |
| 9 | -11.895 | d9 | air | asphere |
| 10 | -12.865 | 1.2 | 1.554 / 63.7 | element 5, asphere |
| 11 | 211.548 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.877E-05 | -1.486E-06 | 1.131E-08 | -3.532E-12 | -5.18E-12 | 6.18E-14 | 0 | 0 |
| 3 | 0 | 1.27E-04 | 1.474E-06 | -1.943E-08 | 1.691E-10 | 4.41E-12 | -7.593E-14 | 0 | 0 |
| 7 | 0 | 1.353E-05 | -2.945E-07 | -1.073E-08 | 7.895E-11 | 0 | 0 | 0 | 0 |
| 9 | 0 | 1.01E-04 | 5.891E-07 | 5.875E-09 | -5.32E-11 | 0 | 0 | 0 | 0 |
| 10 | -2.0433 | -2.215E-05 | 2.462E-07 | 2.645E-09 | -1.305E-10 | 1.132E-12 | 4.62E-16 | -5.637E-17 | 2.221E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.217 | mm | 0.174 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 69.5 | mm | 0.278 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.142 | mm | 0.417 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 96.5 | mm | 0.386 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.731 | mm | 0.579 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

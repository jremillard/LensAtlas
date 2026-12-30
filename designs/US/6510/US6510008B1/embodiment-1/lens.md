# Zoom lens for digital cameras, 10 elements, 7.3 to 21 mm, f/1.85 to 2.69

- lens: US6510008B1/embodiment-1
- source: US6510008B1
- example: Numerical data 1, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 21
- f_number: 1.85 to 2.69
- half_field_deg: 32.44 to 11.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 7.3 to 21 mm at f/1.85 to 2.69, with a half
field of 32.44 to 11.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.3 | 1.85 | 32.44 | 1 | 15.72 | 9.83 | 2.46 | 1.91 | 1 |
| 2 | 14 | 2.24 | not given | 10.98 | 5.74 | 5.53 | 5.27 | 3.4 | 1 |
| 3 | 21 | 2.69 | 11.76 | 15.22 | 1.5 | 1.5 | 7.38 | 5.31 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.851 | 4.51 | 1.48749 / 70.23 | element 1 |
| 2 | 271.369 | d2 | air |  |
| 3 | 28.012 | 1.4 | 1.84666 / 23.78 | element 2 |
| 4 | 8.741 | 5.47 | air |  |
| 5 | -29.323 | 1 | 1.48749 / 70.23 | element 3 |
| 6 | 11.662 | 3.67 | 1.84666 / 23.78 | element 4 |
| 7 | 64.495 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 17.6 | 3.52 | 1.58913 / 61.3 | element 5, asphere |
| 10 | -42.139 | 0.2 | air |  |
| 11 | 11.049 | 4.9 | 1.7725 / 49.6 | element 6 |
| 12 | 132.927 | 0.9 | 1.84666 / 23.78 | element 7 |
| 13 | 7.51 | d13 | air |  |
| 14 | 10.059 | 2.9 | 1.7725 / 49.6 | element 8 |
| 15 | 29 | 1.22 | 1.62004 / 36.26 | element 9 |
| 16 | 8.738 | 0.64 | air |  |
| 17 | 10.354 | 2.71 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -591.785 | d18 | air |  |
| 19 | infinity | 3.5 | 1.51633 / 64.14 | glass plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 4.613 | -1.43478E-04 | -4.77173E-07 | -8.6461E-08 | 2.69691E-09 | -4.11642E-11 |
| 17 | -2.084 | 4.47376E-05 | -2.66743E-06 | 2.51847E-07 | -1.35039E-08 | 2.23343E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.0292 | printed | Numerical data 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.02 | printed | Numerical data 1, in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Numerical data 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.02 | printed | Numerical data 1, in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Numerical data 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.02 | printed | Numerical data 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

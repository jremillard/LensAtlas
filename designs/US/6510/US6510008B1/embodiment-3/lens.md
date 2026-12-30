# Zoom lens for digital cameras, 10 elements, 7.4 to 20.6 mm, f/2.04 to 2.79

- lens: US6510008B1/embodiment-3
- source: US6510008B1
- example: Numerical data 3, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 20.6
- f_number: 2.04 to 2.79
- half_field_deg: 34.33 to 12.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 7.4 to 20.6 mm at f/2.04 to 2.79, with a half
field of 34.33 to 12.92 degrees. The table gives 3 positions.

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
| 1 | 7.4 | 2.04 | 34.33 | 1 | 16.76 | 7.79 | 2.09 | 1.88 | 1 |
| 2 | 14 | 2.44 | not given | 11.28 | 6.48 | 4.16 | 4.51 | 3.09 | 1 |
| 3 | 20.6 | 2.79 | 12.92 | 16.26 | 1.5 | 1.5 | 5.79 | 4.46 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.293 | 5 | 1.48749 / 70.23 | element 1 |
| 2 | 259.135 | d2 | air |  |
| 3 | 30.889 | 1.4 | 1.84666 / 23.78 | element 2 |
| 4 | 8.818 | 5.09 | air |  |
| 5 | -36.716 | 1 | 1.48749 / 70.23 | element 3 |
| 6 | 11.215 | 3.94 | 1.84666 / 23.78 | element 4 |
| 7 | 62.113 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 15.793 | 3.06 | 1.58313 / 59.44 | element 5, asphere |
| 10 | -42.777 | 0.2 | air |  |
| 11 | 11.092 | 4.13 | 1.7725 / 49.6 | element 6 |
| 12 | -267.624 | 2.2 | 1.84666 / 23.78 | element 7 |
| 13 | 7.095 | d13 | air |  |
| 14 | 10.808 | 2.89 | 1.7725 / 49.6 | element 8 |
| 15 | 80.244 | 0.9 | 1.60342 / 38.03 | element 9 |
| 16 | 11.546 | 0.5 | air |  |
| 17 | 14.479 | 2.09 | 1.7433 / 49.32 | element 10, asphere |
| 18 | 138.428 | d18 | air |  |
| 19 | infinity | 3.5 | 1.51633 / 64.14 | glass plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 1.837 | -9.83431E-05 | -1.02768E-06 | -1.96295E-08 | -2.72145E-10 | -3.08581E-12 |
| 17 | -4.834 | -9.21318E-06 | 2.62554E-06 | -5.38485E-08 | -7.8482E-09 | 2.50982E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.0296 | printed | Numerical data 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.02 | printed | Numerical data 3, in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Numerical data 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.02 | printed | Numerical data 3, in text.md |
| f_3 | focal length | position 3 | 20.6 | mm | 0.0824 | printed | Numerical data 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.02 | printed | Numerical data 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

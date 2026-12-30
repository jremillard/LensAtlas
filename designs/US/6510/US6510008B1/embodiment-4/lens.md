# Zoom lens for digital cameras, 10 elements, 7.107 to 19.981 mm, f/2.06 to 2.16

- lens: US6510008B1/embodiment-4
- source: US6510008B1
- example: Numerical data 4, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.107 to 19.981
- f_number: 2.06 to 2.16
- half_field_deg: 32.84 to 12.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 7.107 to 19.981 mm at f/2.06 to 2.16, with a
half field of 32.84 to 12.16 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.107 | 2.06 | 32.84 | 0.77 | 38.42 | 1.87 | 0.7 | 1 |
| 2 | 13.725 | 2.12 | not given | 24.92 | 13.67 | 2.21 | 1.58 | 1 |
| 3 | 19.981 | 2.16 | 12.16 | 36.37 | 1.93 | 2.13 | 2.14 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.47 | 7.48 | 1.48749 / 70.23 | element 1 |
| 2 | 336.818 | d2 | air |  |
| 3 | 57.531 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 16.239 | 8.63 | air |  |
| 5 | -38.244 | 1.18 | 1.48749 / 70.23 | element 3 |
| 6 | 21.265 | 4.53 | 1.84666 / 23.78 | element 4 |
| 7 | 224.764 | d7 | air |  |
| 8 | infinity | 1.94 | air | stop |
| 9 | 44.973 | 1.54 | 1.58913 / 61.3 | element 5, asphere |
| 10 | -39.732 | 0.1 | air |  |
| 11 | 6.394 | 1.54 | 1.7725 / 49.6 | element 6 |
| 12 | 8.307 | 1.11 | 1.84666 / 23.78 | element 7 |
| 13 | 5.01 | d13 | air |  |
| 14 | 7.445 | 3.26 | 1.7725 / 49.6 | element 8 |
| 15 | -14.514 | 1.78 | 1.62004 / 36.26 | element 9 |
| 16 | 5.146 | 3.34 | air |  |
| 17 | 8.689 | 2.98 | 1.48749 / 70.23 | element 10, asphere |
| 18 | -30.459 | d18 | air |  |
| 19 | infinity | 3.5 | 1.51633 / 64.14 | glass plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -6.61131E-05 | 9.06473E-07 | -1.17562E-07 | 2.92652E-09 |
| 17 | 0 | -1.51625E-04 | 6.69952E-06 | -8.83129E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.107 | mm | 0.0284 | printed | Numerical data 4, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.02 | printed | Numerical data 4, in text.md |
| f_2 | focal length | position 2 | 13.725 | mm | 0.0549 | printed | Numerical data 4, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.02 | printed | Numerical data 4, in text.md |
| f_3 | focal length | position 3 | 19.981 | mm | 0.0799 | printed | Numerical data 4, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.02 | printed | Numerical data 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

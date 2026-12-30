# Zoom lens for digital cameras, 9 elements, 7.401 to 20.603 mm, f/1.83 to 2.6

- lens: US6510008B1/embodiment-2
- source: US6510008B1
- example: Numerical data 2, in text.md
- type: zoom lens for digital cameras
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.401 to 20.603
- f_number: 1.83 to 2.6
- half_field_deg: 32.03 to 12.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 7.401 to 20.603 mm at f/1.83 to 2.6, with a
half field of 32.03 to 12.07 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.401 | 1.83 | 32.03 | 1 | 16.31 | 7.95 | 4.4 | 2.26 | 1 |
| 2 | 14.002 | 2.18 | not given | 11.03 | 6.27 | 4.72 | 6.39 | 3.46 | 1 |
| 3 | 20.603 | 2.6 | 12.07 | 14.96 | 2.35 | 1.5 | 8.19 | 4.9 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.206 | 4.9 | 1.48749 / 70.23 | element 1 |
| 2 | 310.915 | d2 | air |  |
| 3 | 32.258 | 1.3 | 1.84666 / 23.78 | element 2 |
| 4 | 8.746 | 4.83 | air |  |
| 5 | -29.551 | 1 | 1.48749 / 70.23 | element 3 |
| 6 | 11.332 | 3.65 | 1.84666 / 23.78 | element 4 |
| 7 | 70.822 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 18.048 | 1.89 | 1.58913 / 61.3 | element 5, asphere |
| 10 | 128.499 | 0.2 | air |  |
| 11 | 13.382 | 3.25 | 1.7725 / 49.6 | element 6 |
| 12 | -68.503 | 0.2 | air |  |
| 13 | 16.004 | 2.73 | 1.741 / 52.64 | element 7 |
| 14 | -100.786 | 0.97 | 1.84666 / 23.78 | element 8 |
| 15 | 6.456 | d15 | air |  |
| 16 | 12.889 | 3.7 | 1.6935 / 53.22 | element 9, asphere |
| 17 | 3330.862 | d17 | air |  |
| 18 | infinity | 3.5 | 1.51633 / 64.14 | glass plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 1.005 | -1.26209E-04 | -4.85305E-08 | -4.45932E-08 | 1.67745E-09 | -2.22788E-11 |
| 16 | 0.334 | -6.24473E-05 | -8.90826E-07 | 1.91196E-07 | -9.31464E-09 | 1.51614E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.401 | mm | 0.0296 | printed | Numerical data 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.02 | printed | Numerical data 2, in text.md |
| f_2 | focal length | position 2 | 14.002 | mm | 0.056 | printed | Numerical data 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.02 | printed | Numerical data 2, in text.md |
| f_3 | focal length | position 3 | 20.603 | mm | 0.0824 | printed | Numerical data 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.02 | printed | Numerical data 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.

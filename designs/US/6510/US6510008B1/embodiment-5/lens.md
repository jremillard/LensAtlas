# Zoom lens for digital cameras, 10 elements, 7.069 to 20.856 mm, f/1.98 to 2

- lens: US6510008B1/embodiment-5
- source: US6510008B1
- example: Numerical data 5, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.069 to 20.856
- f_number: 1.98 to 2
- half_field_deg: 32.81 to 11.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 7.069 to 20.856 mm at f/1.98 to 2, with a half
field of 32.81 to 11.69 degrees. The table gives 3 positions.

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
| 1 | 7.069 | 1.98 | 32.81 | 0.45 | 38.2 | 2.64 | 0.9 | 1 |
| 2 | 14.018 | 2 | not given | 24.91 | 13.74 | 1.91 | 1.65 | 1 |
| 3 | 20.856 | 2 | 11.69 | 36.64 | 2 | 1.6 | 1.97 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.569 | 7.76 | 1.48749 / 70.23 | element 1 |
| 2 | -2083.247 | d2 | air |  |
| 3 | 68.007 | 0.89 | 1.84666 / 23.78 | element 2 |
| 4 | 18.068 | 7.79 | air |  |
| 5 | -36.034 | 0.79 | 1.48749 / 70.23 | element 3 |
| 6 | 22.94 | 4 | 1.84666 / 23.78 | element 4 |
| 7 | 218.61 | d7 | air |  |
| 8 | infinity | 1.47 | air | stop |
| 9 | 13.091 | 1.23 | 1.58913 / 61.3 | element 5, asphere |
| 10 | 46.788 | 0.1 | air |  |
| 11 | 5.835 | 1.51 | 1.7725 / 49.6 | element 6 |
| 12 | 8.105 | 1.07 | 1.84666 / 23.78 | element 7 |
| 13 | 4.552 | d13 | air |  |
| 14 | 7.932 | 3 | 1.7725 / 49.6 | element 8 |
| 15 | 2101.786 | 1.53 | 1.62004 / 36.26 | element 9 |
| 16 | 5.824 | 2.72 | air |  |
| 17 | 6.644 | 2.65 | 1.48749 / 70.23 | element 10, asphere |
| 18 | -47.833 | d18 | air |  |
| 19 | infinity | 3.23 | 1.51633 / 64.14 | glass plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -9.98638E-06 | -1.21268E-05 | 8.25389E-07 | -2.0878E-08 |
| 17 | 0 | -4.72256E-04 | 9.60287E-06 | -3.15343E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.069 | mm | 0.0283 | printed | Numerical data 5, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.02 | printed | Numerical data 5, in text.md |
| f_2 | focal length | position 2 | 14.018 | mm | 0.0561 | printed | Numerical data 5, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.02 | printed | Numerical data 5, in text.md |
| f_3 | focal length | position 3 | 20.856 | mm | 0.0834 | printed | Numerical data 5, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.02 | printed | Numerical data 5, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** A10 of surface 9 is printed 2.08780 x 10^-8. With the minus sign the
  longitudinal error on the axis is below 0.05 mm at all positions, with the printed sign the rim
  ray misses by 2.6 mm at F/2.
- The table was read by an AI from the text of the patent and traced before it was taken.

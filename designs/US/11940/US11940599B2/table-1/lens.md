# Camera lens, 6 elements, 13 mm, f/2.955

- lens: US11940599B2/table-1
- source: US11940599B2
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 2.955
- half_field_deg: 11.198
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 13.01
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.198 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.4 | 1.722 / 29.5 |  |
| 2 | infinity | 3.4 | 1.722 / 29.5 |  |
| 3 | infinity | 1 | air |  |
| 4 | 2.8996 | 1.6209 | 1.536 / 55.656 | element 1, asphere |
| 5 | -5.7866 | 0.2411 | air | asphere |
| 6 | -7.184 | 0.6253 | 1.667 / 20.353 | element 2, asphere |
| 7 | -40.6264 | 0.1424 | air | asphere |
| 8 | -5.5773 | 0.585 | 1.546 / 56.114 | element 3, asphere |
| 9 | 5.9191 | 0.345 | air | asphere |
| 10 | 28.2367 | 0.23 | 1.667 / 20.353 | element 4, asphere |
| 11 | 7.6465 | 1.3962 | air | asphere, stop |
| 12 | 7.1327 | 0.23 | 1.536 / 55.656 | element 5, asphere |
| 13 | 6.9455 | 0.0357 | air | asphere |
| 14 | 11.4972 | 0.3985 | 1.667 / 20.353 | element 6, asphere |
| 15 | -1192.9897 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.518 / 64.197 |  |
| 17 | infinity | 4.6436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.3 | -3.52e-16 | 1.62e-15 | -2.87e-15 | 2.64e-15 | -1.41e-15 | 4.53e-16 | -8.61e-17 | 8.91e-18 | -3.86e-19 |
| 5 | -1.06 | 0.00678 | 0.00447 | -0.00215 | 0.000478 | -6.26e-05 | 4.98e-06 | -2.37e-07 | 6.2e-09 | -6.86e-11 |
| 6 | -6.76 | 0.00672 | 0.00938 | -0.00376 | -0.000699 | 0.00137 | -0.000696 | 0.000184 | -2.5e-05 | 1.37e-06 |
| 7 | 5.63 | 0.00274 | 0.0143 | -0.00686 | -0.0115 | 0.0207 | -0.0141 | 0.00499 | -0.000924 | 7.15e-05 |
| 8 | -20.9 | 0.00165 | 0.0219 | -0.0333 | 0.0285 | -0.0126 | 0.00301 | -0.000397 | 2.74e-05 | -7.75e-07 |
| 9 | 13.6 | -0.00316 | -0.00382 | 0.00155 | -0.000262 | 2.53e-05 | -1.49e-06 | 5.28e-08 | -1.03e-09 | 8.57e-12 |
| 10 | -14.1 | -0.0214 | -0.00841 | 0.00973 | -0.0103 | 0.0063 | -0.00234 | 0.000514 | -6.02e-05 | 2.89e-06 |
| 11 | -13.5 | -1.05e-19 | 2.44e-30 | -3.58e-41 | 3.27e-52 | -1.81e-63 | 5.54e-75 | -7.14e-87 | 5.65e-106 | -6.49e-118 |
| 12 | -59 | -0.0221 | 0.00231 | -0.000174 | 1.02e-05 | -4.18e-07 | 1.1e-08 | -1.76e-10 | 1.54e-12 | -5.59e-15 |
| 13 | -58.6 | -0.0204 | 0.00157 | -5.76e-05 | 1.24e-06 | -1.67e-08 | 1.44e-10 | -7.73e-13 | 2.38e-15 | -3.23e-18 |
| 14 | 11.3 | 2.74e-16 | -2.79e-15 | 8.36e-15 | -1.26e-14 | 1.08e-14 | -5.52e-15 | 1.65e-15 | -2.69e-16 | 1.83e-17 |
| 15 | -59 | -1.78e-45 | 2.94e-67 | -1.33e-89 | 3.14e-112 | -4e-135 | 2.59e-158 | -6.68e-182 | 4.04e-208 | -7.77e-232 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.052 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.6436 | mm | 0.26 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.

# Camera lens, 6 elements

- lens: US11940599B2/table-1
- source: US11940599B2
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 13.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6981 behind surface 11, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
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
| 11 | 7.6465 | 1.3962 | air | , asphere |
| 12 | 7.1327 | 0.23 | 1.536 / 55.656 | element 5, asphere |
| 13 | 6.9455 | 0.0357 | air | asphere |
| 14 | 11.4972 | 0.3985 | 1.667 / 20.353 | element 6, asphere |
| 15 | -1192.9897 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.518 / 64.197 |  |
| 17 | infinity | 4.6436 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.3 | -3.52E-16 | 1.62E-15 | -2.87E-15 | 2.64E-15 | -1.41E-15 | 4.53E-16 | -8.61E-17 |
| 5 | -1.06 | 6.78E-03 | 4.47E-03 | -2.15E-03 | 4.78E-04 | -6.26E-05 | 4.98E-06 | -2.37E-07 |
| 6 | -6.76 | 6.72E-03 | 9.38E-03 | -3.76E-03 | -6.99E-04 | 1.37E-03 | -6.96E-04 | 1.84E-04 |
| 7 | 5.63 | 2.74E-03 | 1.43E-02 | -6.86E-03 | -1.15E-02 | 2.07E-02 | -1.41E-02 | 4.99E-03 |
| 8 | -20.9 | 1.65E-03 | 2.19E-02 | -3.33E-02 | 2.85E-02 | -1.26E-02 | 3.01E-03 | -3.97E-04 |
| 9 | 13.6 | -3.16E-03 | -3.82E-03 | 1.55E-03 | -2.62E-04 | 2.53E-05 | -1.49E-06 | 5.28E-08 |
| 10 | -14.1 | -2.14E-02 | -8.41E-03 | 9.73E-03 | -1.03E-02 | 6.3E-03 | -2.34E-03 | 5.14E-04 |
| 11 | -13.5 | -1.05E-19 | 2.44E-30 | -3.58E-41 | 3.27E-52 | -1.81E-63 | 5.54E-75 | -7.14E-87 |
| 12 | -59 | -2.21E-02 | 2.31E-03 | -1.74E-04 | 1.02E-05 | -4.18E-07 | 1.1E-08 | -1.76E-10 |
| 13 | -58.6 | -2.04E-02 | 1.57E-03 | -5.76E-05 | 1.24E-06 | -1.67E-08 | 1.44E-10 | -7.73E-13 |
| 14 | 11.3 | 2.74E-16 | -2.79E-15 | 8.36E-15 | -1.26E-14 | 1.08E-14 | -5.52E-15 | 1.65E-15 |
| 15 | -59 | -1.78E-45 | 2.94E-67 | -1.33E-89 | 3.14E-112 | -4E-135 | 2.59E-158 | -6.68E-182 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 8.91E-18 | -3.86E-19 |
| 5 | 6.2E-09 | -6.86E-11 |
| 6 | -2.5E-05 | 1.37E-06 |
| 7 | -9.24E-04 | 7.15E-05 |
| 8 | 2.74E-05 | -7.75E-07 |
| 9 | -1.03E-09 | 8.57E-12 |
| 10 | -6.02E-05 | 2.89E-06 |
| 11 | 5.65E-106 | -6.49E-118 |
| 12 | 1.54E-12 | -5.59E-15 |
| 13 | 2.38E-15 | -3.23E-18 |
| 14 | -2.69E-16 | 1.83E-17 |
| 15 | 4.04E-208 | -7.77E-232 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 4.6436 | mm | 0.26 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 13.01 mm follows from the table.

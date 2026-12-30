# Lithography lens for 193 nm, NA 0.725

- lens: US6590715B2/table-1
- source: US6590715B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.725
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"Optical projection system". 29 lenses of quartz and calcium fluoride, two aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.106 from surface 1.
- Stop: surface 40.
- Numerical aperture at the object 0.18125.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -111.14 | 12 | 1.5603 |  |
| 2 | -102.11 | 3.47 | air |  |
| 3 | -99.94 | 8 | 1.5603 |  |
| 4 | 775.47 | 19.1 | air |  |
| 5 | -1169.68 | 26.61 | 1.5603 |  |
| 6 | -190.31 | 0.75 | air |  |
| 7 | -7538.92 | 28.78 | 1.5603 |  |
| 8 | -242.35 | 0.75 | air |  |
| 9 | 453.73 | 31.84 | 1.5603 |  |
| 10 | -497.77 | 0.75 | air |  |
| 11 | 225.79 | 34.83 | 1.5603 |  |
| 12 | -2018.96 | 0.75 | air |  |
| 13 | 160.01 | 41.42 | 1.5603 |  |
| 14 | 90.15 | 37.29 | air |  |
| 15 | -351.08 | 9 | 1.5603 |  |
| 16 | 107.55 | 35.72 | air |  |
| 17 | -141.02 | 9 | 1.5603 |  |
| 18 | 490.2 | 12.18 | air |  |
| 19 | 1155.98 | 22.67 | 1.5603 |  |
| 20 | -209.81 | 0.75 | air |  |
| 21 | 551.99 | 21.87 | 1.5603 |  |
| 22 | -373.78 | 0.75 | air |  |
| 23 | 330.61 | 22.98 | 1.5603 |  |
| 24 | -647.96 | 0.75 | air |  |
| 25 | 305.08 | 23.38 | 1.5603 |  |
| 26 | -551.5 | 0.75 | air |  |
| 27 | 347.08 | 29.51 | 1.5603 |  |
| 28 | 101.2 | 36.61 | air |  |
| 29 | -144.92 | 9 | 1.5603 |  |
| 30 | 155.79 | 36.69 | air |  |
| 31 | -108.51 | 10 | 1.5603 |  |
| 32 | -1179.35 | 3.68 | air |  |
| 33 | -662.63 | 26.99 | 1.5014 |  |
| 34 | -144.04 | 0.75 | air |  |
| 35 | 456.34 | 34.51 | 1.5014 |  |
| 36 | -318.08 | 0.75 | air |  |
| 37 | 416.57 | 40.87 | 1.5014 |  |
| 38 | -292.52 | 18.08 | air |  |
| 39 | -242.77 | 13 | 1.5603 |  |
| 40 | -524.81 | 0.75 | air |  |
| 41 | 385.18 | 13 | 1.5603 |  |
| 42 | 220.24 | 13.94 | air |  |
| 43 | 364.81 | 35.85 | 1.5014 |  |
| 44 | -480.53 | 52.96 | air |  |
| 45 | 219.93 | 30.56 | 1.5603 |  |
| 46 | 1283.35 | 0.75 | air |  |
| 47 | 155.63 | 36.96 | 1.5603 |  |
| 48 | 879.47 | 15.64 | air | asphere |
| 49 | -545.45 | 11 | 1.5603 |  |
| 50 | -3729.69 | 0.75 | air |  |
| 51 | 128.68 | 79.53 | 1.5603 |  |
| 52 | 47.35 | 0.75 | air |  |
| 53 | 43.6 | 12.98 | 1.5014 |  |
| 54 | 102.23 | 0.75 | air |  |
| 55 | 84.41 | 5.89 | 1.5014 |  |
| 56 | 181.53 | 3.04 | air | asphere |
| 57 | infinity | 2 | 1.5014 |  |
| 58 | infinity | 12 | air |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 48 | 0 | 1.093201E-08 | -9.763422E-13 | 1.292451E-17 | -6.387609E-22 |
| 56 | 0 | 7.093201E-08 | 8.638494E-12 | -6.726737E-14 | 2.510662E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the negative lens at the end of the doublet D1 and the first lens
  of the doublet D2. That is the space of 0.75 behind surface 40.
- Aperture: the patent gives the numerical aperture at the image, 0.725. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints +6.387609e-22 for C4 of the asphere on lens L24. Then the path
  difference on the axis is 44 wavelengths. With the minus sign it is 2.5. The minus sign is used.
- Object distance: not printed. 55.106 is calculated from the printed image distance of 12. The
  magnification is then 0.25002, as printed, and the total length 1050.8 (printed 1050).
- With NA 0.725 the path difference on the axis is 2.5 wavelengths. The indices are printed with
  four decimals only. With 1.56033 and 1.50146 it is 0.8 of a wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.

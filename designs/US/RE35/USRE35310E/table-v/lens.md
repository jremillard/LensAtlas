# Projection lens for a television tube, 113.8 mm

- lens: USRE35310E/table-v
- source: USRE35310E
- example: Table V, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Color corrected
projection lens". It throws the picture of a bright one-color tube on a large screen. A weak front
lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the work, and a
strong negative lens stands at the tube. It can be focused for screens at many distances. The table
runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | Z1 | Z2 | object distance |
|---|---|---|---|---|---|
| 1 | 113.8 | -0.122 | 18.98 | 22.09 | 1101.842 |
| 2 | 114.9 | -0.104 | 20.5 | 19.04 | 1272.915 |
| 3 | 117.8 | -0.056 | 24.81 | 10.79 | 2271.084 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.208 | 26 | 1.49354 / 57.34 | asphere |
| 2 | 620.7167 | 6.2518 | air | asphere |
| 3 | -187.0779 | 8 | 1.59495 / 30.70 | asphere |
| 4 | 863.5535 | Z1 | air | asphere |
| 5 | 87.2949 | 25.5 | 1.64128 / 55.19 |  |
| 6 | -198.4495 | 0.2 | air |  |
| 7 | 864.7596 | 8 | 1.59495 / 30.70 | asphere |
| 8 | 100.0126 | Z2 | air | asphere |
| 9 | 164.8389 | 14 | 1.49354 / 57.34 | asphere |
| 10 | -543.7059 | 43.8086 | air | asphere |
| 11 | -53.9053 | 4 | 1.49354 / 57.34 | asphere |
| 12 | -61 | 8.7 | 1.43900 / 55.00 | cooling liquid |
| 13 | infinity | 6.5 | 1.53900 / 59.00 | glass of the tube |
| 14 | infinity | -0.0003 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.7138E-08 | -2.6219E-11 | 2.3371E-14 | -4.0549E-18 | -5.7581E-22 | 3.7161E-25 |
| 2 | 0 | -2.8674E-07 | 3.0963E-11 | 1.4473E-14 | 1.6963E-17 | -8.4215E-21 | 3.6035E-25 |
| 3 | 0 | 4.2304E-07 | 6.6225E-11 | -8.9951E-15 | -6.1368E-18 | -1.2988E-21 | 1.42E-25 |
| 4 | 0 | 1.0031E-06 | 8.3141E-11 | 2.8007E-14 | -2.0575E-17 | 4.4543E-21 | 2.7305E-24 |
| 7 | 0 | -6.3512E-08 | 1.5646E-10 | -8.7382E-14 | 3.0696E-17 | -9.3757E-21 | 1.1178E-24 |
| 8 | 0 | 3.1335E-07 | 2.5228E-10 | -7.7793E-14 | 4.1139E-17 | -9.916E-21 | 1.6425E-24 |
| 9 | 0 | 2.3544E-07 | -1.174E-10 | 5.3503E-14 | -3.4734E-17 | 2.6122E-22 | 4.5851E-24 |
| 10 | 0 | 1.569E-07 | -1.1252E-10 | 2.659E-14 | -2.7785E-17 | -6.5235E-21 | 7.1119E-24 |
| 11 | 0 | -1.1893E-06 | 5.8553E-10 | 2.9907E-14 | -2.5989E-17 | -2.2814E-20 | 1.3396E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 113.8 | mm | 0.2276 | printed | Table V, Table VIII |
| magnification_1 | magnification | position 1 | -0.122 |  | 0.000488 | printed | Table V, Table VIII |
| f_2 | focal length | position 2 | 114.9 | mm | 0.2298 | printed | Table V, Table VIII |
| magnification_2 | magnification | position 2 | -0.104 |  | 0.000416 | printed | Table V, Table VIII |
| f_3 | focal length | position 3 | 117.8 | mm | 0.2356 | printed | Table V, Table VIII |
| magnification_3 | magnification | position 3 | -0.056 |  | 0.000224 | printed | Table V, Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the radius of flat surfaces plano.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Surfaces 13 and 14: the word for a flat surface is missing in the table.
- Asphere: a term of surface 3 is printed as 14200E-24, without its decimal point.
- The table was read by an AI from the text of the patent and traced before it was taken.

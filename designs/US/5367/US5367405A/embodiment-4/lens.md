# Projection television lens with 9 lenses, for several screen sizes, f = 139.87 mm

- lens: US5367405A/embodiment-4
- source: US5367405A
- example: embodiment 4 (Tables 10, 11, 12), in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Fuji Photo Optical. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Glass
lenses in the middle group carry most of the power, plastic lenses with aspheric surfaces correct
the picture. Three groups move by different amounts when the size of the picture changes. The table
runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 3350 | -0.044 | 22.67 | 31.46 | 17.86 |
| 2 | 8614.2 | -0.017 | 22.43 | 33.66 | 12.16 |
| 3 | 1731.9 | -0.088 | 22.89 | 28.67 | 25.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.71 | 9 | 1.4935 / 57.8 | asphere |
| 2 | -1416.9 | d2 | air | asphere |
| 3 | -103.01 | 8 | 1.4935 / 57.8 | asphere |
| 4 | -148.37 | 18.42 | air | asphere |
| 5 | -836.09 | 6 | 1.8126 / 25.5 |  |
| 6 | 205.27 | 17.74 | 1.5914 / 61.3 |  |
| 7 | -883.78 | 0.9 | air |  |
| 8 | 137.81 | 20.17 | 1.5914 / 61.3 |  |
| 9 | -637.23 | 1 | air |  |
| 10 | 156.13 | 14.5 | 1.4935 / 57.8 |  |
| 11 | 2439.2 | d11 | air |  |
| 12 | 2986.5 | 6 | 1.4935 / 57.8 | asphere |
| 13 | 797.35 | d13 | air | asphere |
| 14 | -13879 | 6 | 1.4935 / 57.8 | asphere |
| 15 | -1017.1 | 36.58 | air | asphere |
| 16 | -59.545 | 4 | 1.4935 / 57.8 | asphere |
| 17 | -62.587 | 8 | 1.4335 / 60.2 | cooling liquid |
| 18 | infinity | 6.5 | 1.5710 | tube glass |
| 19 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.02453 | -3.7946E-07 | 5.5088E-12 | -7.257E-15 | 6.9096E-19 |
| 2 | 0 | -1.7894E-07 | 7.6741E-11 | -8.7384E-15 | 3.0338E-20 |
| 3 | 0 | 1.5134E-06 | -1.4667E-10 | 1.5732E-14 | -3.184E-19 |
| 4 | 0 | 1.1665E-06 | -1.9316E-10 | 1.6418E-14 | 3.4118E-19 |
| 12 | 0 | 3.9724E-07 | -3.281E-11 | -8.3365E-15 | -4.4829E-19 |
| 13 | 0 | 6.0639E-07 | -2.6792E-11 | 6.9682E-15 | -2.9251E-18 |
| 14 | 0 | -6.0736E-07 | 1.2929E-10 | -1.9906E-15 | 1.0659E-18 |
| 15 | 0 | -4.8753E-07 | 2.2583E-11 | 4.363E-14 | -1.2237E-17 |
| 16 | 0 | -2.1894E-07 | 7.887E-11 | 3.7675E-14 | -1.0525E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 139.87 | mm | 0.559 | printed | text, embodiment 4 |
| magnification_1 | magnification, position 1 | 1 | -0.044 |  | 0.0005 | printed | Table 11 in text.md |
| bf_1 | paraxial image, from the phosphor (last surface), position 1 | 1 | 0 | mm | 0.2 | printed | Table 10 in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.017 |  | 6.8e-05 | printed | Table 11 in text.md |
| bf_2 | paraxial image, from the phosphor (last surface), position 2 | 2 | 0 | mm | 0.1 | printed | Table 10 in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.088 |  | 0.000352 | printed | Table 11 in text.md |
| bf_3 | paraxial image, from the phosphor (last surface), position 3 | 3 | 0 | mm | 0.81 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed value k of the aspheres is 1 for a surface that is a sphere at its core, so it is 1 +
  K. K = k - 1 is given here.
- The screen distance is printed only for the first position. In the others it is calculated from
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

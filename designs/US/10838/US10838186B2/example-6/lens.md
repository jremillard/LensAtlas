# Lens for watching cells in a flask, magnification 2.19, numerical aperture 0.25

- lens: US10838186B2/example-6
- source: US10838186B2
- example: Example 6, table 6 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope optical system for finite distances by Olympus that images living cells through the
bottom of their container directly onto a camera sensor. It fits under the stage of an incubator.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.25.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52287 / 59.89 | glass plate under the sample |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 2 | 1.52287 / 59.89 | glass plate under the sample |
| 4 | infinity | 3.07 | air |  |
| 5 | 243.729 | 1.55 | 1.88300 / 40.76 |  |
| 6 | -9.112 | 0.3 | air |  |
| 7 | 9.365 | 2.2 | 1.48749 / 70.23 |  |
| 8 | -6.752 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -6.752 | 1.05 | 1.77250 / 49.60 |  |
| 10 | -12.637 | 0.15 | air |  |
| 11 | 4.526 | 1.46 | 1.74320 / 49.29 | asphere |
| 12 | 4.739 | 0.01 | 1.56444 / 43.79 |  |
| 13 | 4.739 | 1.05 | 1.80000 / 29.84 |  |
| 14 | 3.05 | 1 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 5.634 | 1.33 | 2.00100 / 29.13 |  |
| 17 | -154.706 | 0.01 | 1.56444 / 43.79 |  |
| 18 | -154.706 | 1.05 | 1.59270 / 35.31 |  |
| 19 | 3.357 | 2.73 | air |  |
| 20 | -2.62 | 1.05 | 1.59270 / 35.31 |  |
| 21 | -6.07 | 0.01 | 1.56444 / 43.79 |  |
| 22 | -6.07 | 2.62 | 1.85135 / 40.10 |  |
| 23 | -5.53 | 0.1 | air | asphere |
| 24 | 21.919 | 2.59 | 2.00100 / 29.13 |  |
| 25 | -19.005 | 6.93 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 27 | infinity | 0.03 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -2.04052E-04 | -1.74659E-05 |
| 23 | 0 | -1.89384E-05 | -2.62803E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.19 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 78.82 mm. With the printed d line indices it is 91.39 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 % or as well as can be expected of a lens that is nearly afocal, and the image falls
  on the printed plane.
- The object lies on surface 1, on the bottom of the container.
- The table was read by an AI from the text of the patent and traced before it was taken.

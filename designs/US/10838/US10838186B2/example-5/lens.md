# Lens for watching cells in a flask, magnification 2.21, numerical aperture 0.25

- lens: US10838186B2/example-5
- source: US10838186B2
- example: Example 5, table 5 in text.md
- type: microscope objective
- elements: 13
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
- Stop: surface 13.
- Numerical aperture at the object 0.25.
- Field: not given in the text.
- The object lies on surface 1, on the bottom of the container.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52287 / 59.89 | glass plate under the sample |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 2 | 1.52287 / 59.89 | glass plate under the sample |
| 4 | infinity | 3.3 | air |  |
| 5 | 23.088 | 1.71 | 1.88300 / 40.76 |  |
| 6 | -14.941 | 0.3 | air |  |
| 7 | 25.077 | 1.37 | 1.65844 / 50.88 |  |
| 8 | -380.487 | 0.01 | 1.56384 / 60.67 |  |
| 9 | -380.487 | 1.05 | 1.74320 / 49.34 |  |
| 10 | 6.692 | 4.11 | air |  |
| 11 | 19.443 | 2.1 | 1.81600 / 46.62 |  |
| 12 | -12.891 | 1.16 | air |  |
| 13 | infinity | 0.45 | air | stop |
| 14 | 7.785 | 2.57 | 1.58233 / 59.30 | asphere |
| 15 | -100.674 | 0.2 | air | asphere |
| 16 | 15.351 | 3.9 | 1.51633 / 64.14 |  |
| 17 | -83681.098 | 0.01 | 1.56384 / 60.67 |  |
| 18 | -83681.098 | 1.03 | 1.80440 / 39.59 |  |
| 19 | 3.873 | 4.43 | air |  |
| 20 | -3.165 | 1.05 | 1.60562 / 43.70 |  |
| 21 | 16.514 | 0.01 | 1.56384 / 60.67 |  |
| 22 | 16.514 | 2.87 | 1.69680 / 55.53 |  |
| 23 | -7.895 | 1.05 | air |  |
| 24 | 8.662 | 2.84 | 1.84666 / 23.78 |  |
| 25 | 116.129 | 2.43 | air |  |
| 26 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 27 | infinity | 0.4 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0.53 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.31 | -7.5383E-05 | 2.0446E-07 | 8.4462E-09 |
| 15 | 0 | 1.2168E-04 | 1.262E-07 | 6.4389E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.21 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 90.54 mm. With the printed d line indices it is 102.7 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 % or as well as can be expected of a lens that is nearly afocal, and the image falls
  on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

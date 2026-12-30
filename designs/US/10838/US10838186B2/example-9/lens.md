# Lens for watching cells in a flask, magnification 2.91, numerical aperture 0.25

- lens: US10838186B2/example-9
- source: US10838186B2
- example: Example 9, table 9 in text.md
- type: microscope objective
- elements: 12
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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52287 / 59.89 | glass plate under the sample |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 2 | 1.52287 / 59.89 | glass plate under the sample |
| 4 | infinity | 3.3 | air |  |
| 5 | -28.604 | 1.6 | 1.88300 / 40.76 |  |
| 6 | -7.975 | 0.3 | air |  |
| 7 | 19.12 | 2.8 | 1.65844 / 50.88 |  |
| 8 | -6.26 | 1.05 | 1.74320 / 49.34 |  |
| 9 | infinity | 5.16 | air |  |
| 10 | 12.24 | 1.5 | 1.77250 / 49.60 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.45 | air |  |
| 15 | 7.785 | 2.57 | 1.58233 / 59.30 | asphere |
| 16 | -100.674 | 0.2 | air | asphere |
| 17 | 4.315 | 1.76 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.04 | 1.80440 / 39.59 |  |
| 19 | 2.347 | 1.89 | air |  |
| 20 | -3.099 | 1.05 | 1.60562 / 43.70 |  |
| 21 | infinity | 1.94 | 1.69680 / 55.53 |  |
| 22 | -15.194 | 2.85 | air |  |
| 23 | 17.97 | 4.31 | 1.84666 / 23.78 |  |
| 24 | -12.226 | 0.8 | air |  |
| 25 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 28 | infinity | 0.53 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.31 | -7.5383E-05 | 2.0446E-07 | 8.4462E-09 |
| 16 | 0 | 1.2168E-04 | 1.262E-07 | 6.4389E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.91 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 1275.99 mm. With the printed d line indices it is -845.1 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 % or as well as can be expected of a lens that is nearly afocal, and the image falls
  on the printed plane.
- The object lies on surface 1, on the bottom of the container.
- The table was read by an AI from the text of the patent and traced before it was taken.

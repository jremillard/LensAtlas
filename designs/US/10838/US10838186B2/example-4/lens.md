# Lens for watching cells in a flask, magnification 2.17, numerical aperture 0.25

- lens: US10838186B2/example-4
- source: US10838186B2
- example: Example 4, table 4 in text.md
- type: microscope objective
- elements: 11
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
| 5 | -24.288 | 1.6 | 1.88300 / 40.76 |  |
| 6 | -8.772 | 0.3 | air |  |
| 7 | 34.327 | 2.8 | 1.65844 / 50.88 |  |
| 8 | -6.1 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -6.1 | 1.05 | 1.74320 / 49.34 |  |
| 10 | -36.654 | 7.01 | air |  |
| 11 | 12.204 | 3.23 | 1.81600 / 46.62 |  |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 7.785 | 2.57 | 1.58233 / 59.30 | asphere |
| 15 | -100.674 | 0.15 | air | asphere |
| 16 | 4.232 | 1.66 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.01 | 1.56444 / 43.79 |  |
| 18 | infinity | 1.03 | 1.80610 / 40.92 |  |
| 19 | 2.406 | 2 | air |  |
| 20 | -3.423 | 1.05 | 1.60562 / 43.70 |  |
| 21 | infinity | 2.38 | air |  |
| 22 | 12.224 | 3.1 | 1.84666 / 23.78 |  |
| 23 | -12.224 | 2.1 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.31 | -7.5383E-05 | 2.0446E-07 | 8.4462E-09 |
| 15 | 0 | 1.2168E-04 | 1.262E-07 | 6.4389E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.17 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 16.86 mm. With the printed d line indices it is 17.25 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 %, and the image falls on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Lens for watching cells in a flask, magnification 2.26, numerical aperture 0.25

- lens: US10838186B2/example-3
- source: US10838186B2
- example: Example 3, table 3 in text.md
- type: microscope objective
- elements: 12
- surfaces: sphere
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

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 11.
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
| 4 | infinity | 5.28 | air |  |
| 5 | -97.311 | 3 | 1.88300 / 40.76 |  |
| 6 | -8.612 | 0.3 | air |  |
| 7 | 12.821 | 2.58 | 1.48749 / 70.23 |  |
| 8 | -6.949 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -6.949 | 1.05 | 1.77250 / 49.60 |  |
| 10 | -99.966 | 1.11 | air |  |
| 11 | infinity | 0.86 | air | stop |
| 12 | 7.295 | 2.93 | 1.81600 / 46.62 |  |
| 13 | -4.098 | 0.01 | 1.56444 / 43.79 |  |
| 14 | -4.098 | 1.05 | 1.80000 / 29.84 |  |
| 15 | 4.324 | 0.59 | air |  |
| 16 | 5.511 | 3.04 | 2.00100 / 29.13 |  |
| 17 | 695.145 | 0.01 | 1.56444 / 43.79 |  |
| 18 | 695.145 | 1.05 | 1.59270 / 35.31 |  |
| 19 | 3.573 | 2.53 | air |  |
| 20 | -3.432 | 1.05 | 1.75211 / 25.05 |  |
| 21 | -5.431 | 1.06 | air |  |
| 22 | 22.877 | 2.01 | 2.00100 / 29.13 |  |
| 23 | -18.033 | 8 | air |  |
| 24 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 27 | infinity | 0.53 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.26 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 10.6 mm. With the printed d line indices it is 10.65 mm. The patent
  uses 630 nm as its main wavelength; with indices for that color the printed focal length fits
  within 1 %, and the image falls on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Lens for watching cells in a flask, magnification 2.3, numerical aperture 0.25

- lens: US10838186B2/example-10
- source: US10838186B2
- example: Example 10, table 10 in text.md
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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.52287 / 59.89 | glass plate under the sample |
| 2 | infinity | 1 | air |  |
| 3 | infinity | 2 | 1.52287 / 59.89 | glass plate under the sample |
| 4 | infinity | 3.3 | air |  |
| 5 | -14.459 | 3 | 1.88300 / 40.76 |  |
| 6 | -6.765 | 0.3 | air |  |
| 7 | 16.543 | 2.6 | 1.48749 / 70.23 |  |
| 8 | -6.041 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -6.041 | 1.05 | 1.77250 / 49.60 |  |
| 10 | -26.61 | 1.12 | air |  |
| 11 | infinity | 0.85 | air | stop |
| 12 | 7.577 | 2.76 | 1.81600 / 46.62 |  |
| 13 | -4.107 | 0.01 | 1.56444 / 43.79 |  |
| 14 | -4.107 | 1.05 | 1.80000 / 29.84 |  |
| 15 | 4.336 | 0.2 | air |  |
| 16 | 4.853 | 3.11 | 2.00100 / 29.13 |  |
| 17 | -49.621 | 0.01 | 1.56444 / 43.79 |  |
| 18 | -49.621 | 1.05 | 1.59270 / 35.31 |  |
| 19 | 3.422 | 2.71 | air |  |
| 20 | -3.301 | 1.05 | 1.80810 / 22.76 |  |
| 21 | -4.977 | 0.2 | air |  |
| 22 | 26.146 | 1.97 | 2.00100 / 29.13 |  |
| 23 | -14.953 | 10.81 | air |  |
| 24 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 27 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.3 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 9.5 mm. With the printed d line indices it is 9.516 mm. The patent
  uses 630 nm as its main wavelength; with indices for that color the printed focal length fits
  within 1 %, and the image falls on the printed plane.
- The object lies on surface 1, on the bottom of the container.
- The table was read by an AI from the text of the patent and traced before it was taken.

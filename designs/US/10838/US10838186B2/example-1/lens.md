# Lens for watching cells in a flask, magnification 2.2, numerical aperture 0.25

- lens: US10838186B2/example-1
- source: US10838186B2
- example: Example 1, table 1 in text.md
- type: microscope objective
- elements: 14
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
- Stop: surface 15.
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
| 5 | infinity | 1.85 | 1.80100 / 34.97 |  |
| 6 | -7.721 | 0.3 | air |  |
| 7 | 13.654 | 2.7 | 1.48749 / 70.23 |  |
| 8 | -6.252 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -6.252 | 1.05 | 1.77250 / 49.60 |  |
| 10 | -18.169 | 0.35 | air |  |
| 11 | 5.595 | 2.36 | 1.80610 / 40.92 |  |
| 12 | -8.003 | 0.01 | 1.56444 / 43.79 |  |
| 13 | -8.003 | 1.05 | 1.80000 / 29.84 |  |
| 14 | 3.127 | 1.1 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 5.022 | 2.48 | 1.83481 / 42.73 |  |
| 17 | -5.022 | 0.01 | 1.56444 / 43.79 |  |
| 18 | -5.022 | 1.05 | 1.59270 / 35.31 |  |
| 19 | 3.348 | 2 | air |  |
| 20 | -3.127 | 1.05 | 1.59551 / 39.24 |  |
| 21 | infinity | 0.01 | 1.56444 / 43.79 |  |
| 22 | infinity | 2.5 | 1.77250 / 49.60 |  |
| 23 | -6.37 | 0.85 | air |  |
| 24 | 18.169 | 2.4 | 1.77250 / 49.60 |  |
| 25 | -18.169 | 4.04 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.14 | filter or cover glass |
| 27 | infinity | 6 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.2 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 31.97 mm. With the printed d line indices it is 32.46 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 %, and the image falls on the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

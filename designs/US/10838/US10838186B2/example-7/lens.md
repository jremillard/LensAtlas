# Lens for watching cells in a flask, magnification 2.17, numerical aperture 0.25

- lens: US10838186B2/example-7
- source: US10838186B2
- example: Example 7, table 7 in text.md
- type: microscope objective
- elements: 10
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
| 5 | -17.116 | 1.45 | 1.88300 / 40.76 |  |
| 6 | -9.467 | 0.3 | air |  |
| 7 | -80.677 | 2.5 | 1.48749 / 70.23 |  |
| 8 | -4.282 | 0.01 | 1.56444 / 43.79 |  |
| 9 | -4.282 | 1.05 | 1.77250 / 49.60 |  |
| 10 | -11.259 | 1.2 | air |  |
| 11 | 7.039 | 2.42 | 1.74320 / 49.29 | asphere |
| 12 | -11.266 | 0.54 | air | asphere |
| 13 | infinity | 0.17 | air | stop |
| 14 | 5.246 | 1.53 | 1.48749 / 70.23 |  |
| 15 | 10.457 | 0.01 | 1.56444 / 43.79 |  |
| 16 | 10.457 | 1.03 | 1.80518 / 25.42 |  |
| 17 | 2.683 | 1.8 | air |  |
| 18 | -2.331 | 1.05 | 1.51633 / 64.14 | asphere |
| 19 | -5.902 | 0.29 | air | asphere |
| 20 | 76.798 | 1.74 | 2.00100 / 29.13 |  |
| 21 | -9.413 | 10.59 | air |  |
| 22 | infinity | 0.3 | 1.51633 / 64.14 | filter or cover glass |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover glass |
| 25 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -4.05643E-04 | 1.38859E-06 |
| 12 | 0 | 4.96446E-04 | 1.13439E-06 |
| 18 | 0 | 1.24638E-02 | 1.93545E-04 |
| 19 | 0 | 5.80707E-03 | -4.19952E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.17 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 7.23 mm. With the printed d line indices it is 7.219 mm. The patent
  uses 630 nm as its main wavelength; with indices for that color the printed focal length fits
  within 1 %, and the image falls on the printed plane.
- The object lies on surface 1, on the bottom of the container.
- The table was read by an AI from the text of the patent and traced before it was taken.

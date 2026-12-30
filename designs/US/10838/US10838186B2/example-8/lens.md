# Lens for watching cells in a flask, magnification 2.18, numerical aperture 0.25

- lens: US10838186B2/example-8
- source: US10838186B2
- example: Example 8, table 8 in text.md
- type: microscope objective
- elements: 8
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
| 4 | infinity | 6.34 | air |  |
| 5 | 17.668 | 3 | 1.48749 / 70.23 |  |
| 6 | -12.943 | 1.2 | air |  |
| 7 | 6.989 | 2.93 | 1.74320 / 49.29 | asphere |
| 8 | 78.924 | 0.1 | air | asphere |
| 9 | 6.777 | 2.61 | 1.77250 / 49.60 |  |
| 10 | 4.943 | 1.84 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | -5.968 | 1.03 | 1.80610 / 40.92 | asphere |
| 13 | 17.508 | 1.9 | air | asphere |
| 14 | -4.004 | 1.48 | 1.77250 / 49.60 |  |
| 15 | -5.207 | 0.3 | air |  |
| 16 | 89.963 | 2.25 | 2.00100 / 29.13 |  |
| 17 | -10.187 | 9.99 | air |  |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | 2.358E-05 | 1.05549E-06 |
| 8 | 0 | 5.10654E-04 | -2.06296E-06 |
| 12 | 0 | -5.3704E-03 | 1.55899E-04 |
| 13 | 0 | -1.11504E-03 | 2.63198E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -2.18 |  | 0.012 | printed | table of the conditions, βd |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 16.04 mm. With the printed d line indices it is 16.25 mm. The
  patent uses 630 nm as its main wavelength; with indices for that color the printed focal length
  fits within 1 %, and the image falls on the printed plane.
- The object lies on surface 1, on the bottom of the container.
- The table was read by an AI from the text of the patent and traced before it was taken.

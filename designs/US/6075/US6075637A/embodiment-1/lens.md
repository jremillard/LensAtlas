# Laser scanning lens for color prints, 4 elements, embodiment 1

- lens: US6075637A/embodiment-1
- source: US6075637A
- example: Embodiment 1 in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.3
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens by Minolta that writes color pictures on film with a red, a green and a blue laser
beam. Lenses of glass with high and low dispersion keep the three colors together along the scan
line. The last lens is long and thin; its front or rear face has no axis of symmetry and works
mostly across the scan line. From the patent "Laser beam scanning optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- y is along the scan line, x across it. The patent calls the direction across z.
- XY polynomial: z = sum of the coefficients times x^m y^n. The curvature is only in the terms.
- The Abbe number is at the d line.

## System

- Object at a distance of -867 from surface 1. That is along the scan line (y): the light converges
  to that point. Across it (x) the object is a line on the turning mirror, 33 in front of surface 1.
- Stop: 33 in front of surface 1. It is the turning mirror.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text. Use a half scan angle of 25 degrees for drawings.
- Image plane: at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -91.12 | 7 | 1.82489 / 23.82 | element 1 |
| 2 | sphere | -829.02 | 2.51 | air |  |
| 3 | sphere | -612.32 | 15 | 1.51118 / 64.2 | element 2 |
| 4 | sphere | -78.8 | 3 | air |  |
| 5 | sphere | 545.44 | 15 | 1.51118 / 64.2 | element 3 |
| 6 | sphere | -175.46 | 92.4 | air |  |
| 7 | XY polynomial | infinity | 7.09 | 1.51882 / 56.38 | element 4 |
| 8 | sphere | infinity | 195 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 7 |
|---|---|
| K | 0 |
| x^0 y^1 | -0.00403924 |
| x^0 y^2 | -5.67375E-05 |
| x^0 y^3 | -1.44489E-07 |
| x^0 y^4 | 1.29906E-08 |
| x^0 y^5 | 1.64333E-11 |
| x^0 y^6 | -5.60506E-13 |
| x^0 y^7 | -1.5839E-15 |
| x^0 y^8 | 9.27712E-18 |
| x^0 y^9 | 4.37992E-20 |
| x^0 y^10 | -6.0624E-23 |
| x^2 y^0 | 0.0100058 |
| x^2 y^1 | -3.99575E-07 |
| x^2 y^2 | -2.65668E-07 |
| x^2 y^3 | -6.26684E-11 |
| x^2 y^4 | 7.95788E-12 |
| x^2 y^5 | 3.73978E-15 |
| x^2 y^6 | -1.13544E-16 |
| x^2 y^7 | -3.65112E-20 |
| x^2 y^8 | -8.78322E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beta | magnification along the scan line | paraxial, near the axis | 0.3 |  | 0.006 | printed | Table 7 in text.md |
| f12 | focal length of lens 1 | surfaces 1 to 2 | -125 | mm | 1 | printed | Table 7 in text.md |
| f34 | focal length of lens 2 | surfaces 3 to 4 | 175 | mm | 1 | printed | Table 7 in text.md |
| f56 | focal length of lens 3 | surfaces 5 to 6 | 259 | mm | 4 | printed | Table 7 in text.md |
| f78 | focal length of lens 4 along the scan line | surfaces 7 to 8 | -16986 | mm | 1 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light arrives converging along the scan line: without the lenses it would come to a point 900
  mm behind the turning mirror. Across the scan line it comes to a line on the mirror.
- The surface with XY terms is not symmetric in y, because the light reaches the polygon mirror from
  the side.
- Rays were traced in space at -25, -10, 0, 10 and 25 degrees. They land at -118.3, -47.0, 0.4,
  47.9, 119.5 mm. The focus along the scan line lies 0.0, -0.2, 0.1, 0.1, -0.1 mm behind the image
  plane, the one across it -4.2, -1.1, -0.1, -0.1, -0.8 mm.
- The table numbers the reflecting surface of the polygon mirror S0 and the image plane S9.
- The table was read by an AI from the text of the patent and traced before it was taken.

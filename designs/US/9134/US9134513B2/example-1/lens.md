# Projection lens for a microparticle device, 5 elements, 17.63 mm

- lens: US9134513B2/example-1
- source: US9134513B2
- example: Example 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.63
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a microparticle device by ITRI from the patent "Projection lens, projection
device and optically-induced microparticle device". It has 5 elements with 4 aspheric surfaces. The
focal length is 17.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 150 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.876157 | 5 | 1.5356 / 56 | asphere |
| 2 | 5.408633 | 12.7951 | air | asphere |
| 3 | 17.92149 | 3.776102 | 1.77 / 49.6 |  |
| 4 | -938.597 | 7.771521 | air |  |
| 5 | infinity | 5.405857 | air | stop |
| 6 | -8.57906 | 3 | 1.85 / 23.8 |  |
| 7 | -108.036 | 5.375016 | 1.5 / 81.1 |  |
| 8 | -11.7355 | 0.1 | air |  |
| 9 | 20.02679 | 8.059827 | 1.53 / 56 | asphere |
| 10 | -14.8362 | 18.71721 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.87164 | -5.42E-05 | -6.37E-07 | 2.14E-09 |
| 2 | -0.86402 | -1.3886247E-04 | -2.7E-06 | 1.27E-08 |
| 9 | -2.57878 | -1E-05 | 1.28E-07 | -4.34E-10 |
| 10 | -0.00347 | 8.09E-05 | 1.55E-08 | 6.268E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.63 | mm | 0.176 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a magnification of 10 between the display (image side here) and the projection
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.

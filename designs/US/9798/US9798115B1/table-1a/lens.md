# Tiny wafer lens for endoscopes, 0.451 mm f/3.3, field 110 degrees, example 1

- lens: US9798115B1/table-1a
- source: US9798115B1
- example: Tables 1A to 1C, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.451
- f_number: 3.3
- wavelength_um: 0.5893
- reading: AI

## Description

A camera lens two millimeters long by OmniVision for endoscopes, from the patent "Compact
three-surface wafer-level lens systems". Three small lenses are molded onto glass plates, many at
once on a whole wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the D line (589.3 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Aperture: 0.192 mm diameter at the stop.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.517 / 63 | 226 |
| 2 | infinity | 0.02 | 1.511 / 57 | 222 |
| 3 | 0.235 | 0.1814 | air | 223, asphere |
| 4 | 0.374 | 0.0928 | 1.590 / 31 | 232/233, asphere |
| 5 | infinity | 0.25 | 1.517 / 63 | 236 |
| 6 | infinity | 0.255 | 1.517 / 63 | 238/STO, aperture stop |
| 7 | infinity | 0.1008 | 1.511 / 57 | 234 |
| 8 | -0.3227 | 0.05 | air | 235, asphere |
| 9 | infinity | 0.405 | 1.517 / 63 | 256 |
| 10 | infinity | 0.4 | 1.517 / 63 | CG |
| 11 | infinity | 0.045 | air | Gap |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.6821 | 2.9977E+00 | -3.221547E+02 | 7.8649826E+03 | -9.6105453E+04 | 4.3440737E+05 | 0 |
| 4 | -0.575 | 4.28E-01 | -1.838806E+02 | 9.0162761E+03 | -1.93405E+05 | 1.4438676E+06 | 0 |
| 8 | -1.0648 | -2.8303E+00 | 5.547405E+02 | -3.2309038E+04 | 8.7828232E+05 | -1.1133684E+07 | 5.3006285E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.451 | mm | 0.0013 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 2.1 | mm | 0.0001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed is a working F-number of 3.3.
- With the printed object distance of 10 the light on the axis is sharpest 0.0465 behind the cover
  glass at full aperture, the table prints 0.045. So the table with all aspheric terms is right.
- The spaces of the table add up to the printed total length of 2.10.
- The table was read by an AI from the text of the patent and traced before it was taken.

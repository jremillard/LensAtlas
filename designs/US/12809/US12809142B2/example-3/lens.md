# Headset eyepiece, 3 elements, 18.94 mm

- lens: US12809142B2/example-3
- source: US12809142B2
- example: Numerical Example 3, in text.md
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.94
- f_number: not given
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Display apparatus". It has 3 elements
and three aspheric surfaces. The focal length is 18.94 mm, with a half field of 60 degrees. The
light is reflected twice between a half mirror and a polarizing mirror, so the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 6 mm diameter at the stop.
- Half field: 60 degrees.
- Image: surface 16, sphere with the radius 53.3.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate |
| 3 | sphere | infinity | 0.1 | 1.51 / 50 | plane plate |
| 4 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate |
| 5 | sphere | infinity | 9.6 | 1.544 / 56.2 | element 1 |
| 6 | even asphere | -61.371 | -9.6 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.2 | 1.58 / 50 | plane plate, passed again |
| 8 | sphere | infinity | 0.2 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | 9.6 | 1.544 / 56.2 | element 1, passed again |
| 10 | even asphere | -61.371 | 3 | 1.66 / 21 | element 2 |
| 11 | even asphere | -63.802 | 4.46 | air |  |
| 12 | sphere | 54.4 | 0.2 | 1.58 / 50 | element 0, passed again |
| 13 | sphere | 54.2 | 0.2 | 1.49 / 50 | element 0, passed again |
| 14 | sphere | 54 | 0.7 | 1.51633 / 64.1 | element 3 |
| 15 | sphere | 53.3 | 0 | air |  |
| 16 | sphere | 53.3 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.69732E-07 | -4.58512E-10 | 1.04438E-12 | -1.18179E-15 | 5.77673E-19 |
| 10 | 0 | 1.69732E-07 | -4.58512E-10 | 1.04438E-12 | -1.18179E-15 | 5.77673E-19 |
| 11 | 0 | 2.90606E-05 | -6.94977E-08 | 9.77055E-11 | -7.27403E-14 | 1.95997E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.94 | mm | 0.015 | printed | Various data of Numerical Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.03 | printed | Various data of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The table was read by an AI from the text of the patent and traced before it was taken.

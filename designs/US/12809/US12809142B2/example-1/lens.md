# Headset eyepiece, 2 elements, 14.48 mm

- lens: US12809142B2/example-1
- source: US12809142B2
- example: Numerical Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.48
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Display apparatus". It has 2 elements
and three aspheric surfaces. The focal length is 14.48 mm, with a half field of 45 degrees. The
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
- Half field: 45 degrees.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate |
| 3 | sphere | infinity | 0.1 | 1.51 / 50 | plane plate |
| 4 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate |
| 5 | sphere | infinity | 7 | 1.545 / 56.2 | element 1 |
| 6 | even asphere | -44.529 | -7 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.2 | 1.58 / 50 | plane plate, passed again |
| 8 | sphere | infinity | 0.2 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | 7 | 1.545 / 56.2 | element 1, passed again |
| 10 | even asphere | -44.529 | 3.5 | 1.64 / 22.5 | element 2 |
| 11 | even asphere | -332.092 | 1.08 | air |  |
| 12 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate, passed again |
| 13 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate, passed again |
| 14 | sphere | infinity | 1.2 | air |  |
| 15 | sphere | infinity | 0.7 | 1.51633 / 64.1 | plane plate |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.0793E-07 | -1.20647E-09 | 9.57432E-12 | -2.62069E-14 | 3.48383E-17 |
| 10 | 0 | 1.0793E-07 | -1.20647E-09 | 9.57432E-12 | -2.62069E-14 | 3.48383E-17 |
| 11 | 0 | 5.45637E-05 | -6.07318E-07 | 2.7478E-09 | -6.6515E-12 | 6.85403E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.48 | mm | 0.015 | printed | Various data of Numerical Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.03 | printed | Various data of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The display is bent to a cylinder with a radius of 37.000 mm in the long direction and is straight
  in the short one. The file gives it as a plane.
- The table was read by an AI from the text of the patent and traced before it was taken.

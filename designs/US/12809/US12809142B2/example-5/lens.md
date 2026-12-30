# Headset eyepiece, 6 elements, 13.74 mm

- lens: US12809142B2/example-5
- source: US12809142B2
- example: Numerical Example 5, in text.md
- type: headset eyepiece
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.74
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Display apparatus". It has 6 elements
and three aspheric surfaces. The focal length is 13.74 mm, with a half field of 50 degrees. The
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
- Half field: 50 degrees.
- Image: surface 17, sphere with the radius 43.96.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | sphere | -37.898 | 0.2 | 1.49 / 50 | element 1 |
| 3 | sphere | -37.698 | 0.1 | 1.51 / 50 | element 2 |
| 4 | sphere | -37.598 | 0.2 | 1.58 / 50 | element 3 |
| 5 | sphere | -37.398 | 6.5 | 1.54 / 56 | element 4 |
| 6 | even asphere | -24.733 | -6.5 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | -37.398 | -0.2 | 1.58 / 50 | element 3, passed again |
| 8 | sphere | -37.598 | 0.2 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | -37.398 | 6.5 | 1.54 / 56 | element 4, passed again |
| 10 | even asphere | -24.733 | 2 | 1.64 / 22 | element 5 |
| 11 | even asphere | -1305.271 | 0.5 | air |  |
| 12 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate, passed again |
| 13 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate, passed again |
| 14 | sphere | infinity | 0.76 | air |  |
| 15 | sphere | 44.66 | 0.7 | 1.51633 / 64.1 | element 6 |
| 16 | sphere | 43.96 | 0 | air |  |
| 17 | sphere | 43.96 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 7.86898E-08 | -9.99204E-09 | 6.36425E-11 | -2.20795E-13 | 2.88649E-16 |
| 10 | 0 | 7.86898E-08 | -9.99204E-09 | 6.36425E-11 | -2.20795E-13 | 2.88649E-16 |
| 11 | 0 | -1.14287E-04 | 5.91339E-07 | -2.28815E-09 | 5.16921E-12 | -5.1121E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.74 | mm | 0.015 | printed | Various data of Numerical Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.03 | printed | Various data of Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The table was read by an AI from the text of the patent and traced before it was taken.

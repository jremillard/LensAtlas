# Headset eyepiece, 4 elements, 14.67 mm

- lens: US12809142B2/example-4
- source: US12809142B2
- example: Numerical Example 4, in text.md
- type: headset eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.67
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Display apparatus". It has 4 elements
and four aspheric surfaces. The focal length is 14.67 mm, with a half field of 45 degrees. The light
is reflected twice between a half mirror and a polarizing mirror, so the eyepiece is short.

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
- Image: surface 18, sphere with the radius 42.5.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 15 | air | pupil of the eye, stop |
| 2 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate |
| 3 | sphere | infinity | 0.1 | 1.51 / 50 | plane plate |
| 4 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate |
| 5 | sphere | infinity | 6.5 | 1.54 / 56 | element 1 |
| 6 | even asphere | -47.217 | -6.5 | mirror | half mirror or reflecting polarizer |
| 7 | sphere | infinity | -0.2 | 1.58 / 50 | plane plate, passed again |
| 8 | sphere | infinity | 0.2 | mirror | half mirror or reflecting polarizer |
| 9 | sphere | infinity | 6.5 | 1.54 / 56 | element 1, passed again |
| 10 | even asphere | -47.217 | 3 | 1.607 / 27 | element 2 |
| 11 | sphere | infinity | 0.2 | 1.58 / 50 | plane plate, passed again |
| 12 | sphere | infinity | 0.2 | 1.49 / 50 | plane plate, passed again |
| 13 | sphere | infinity | 0.5 | air |  |
| 14 | even asphere | 33.118 | 3.14 | 1.53 / 55 | element 3 |
| 15 | even asphere | 63.161 | 1.33 | air |  |
| 16 | sphere | 43.2 | 0.7 | 1.51633 / 64.1 | element 4 |
| 17 | sphere | 42.5 | 0 | air |  |
| 18 | sphere | 42.5 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.38181E-07 | 7.61577E-10 | 1.97719E-12 | -1.54347E-14 | 2.91621E-17 |
| 10 | 0 | -1.38181E-07 | 7.61577E-10 | 1.97719E-12 | -1.54347E-14 | 2.91621E-17 |
| 14 | 0 | -1.07263E-04 | 2.05131E-07 | 0 | 0 | 0 |
| 15 | 0 | -1.04715E-04 | 2.21415E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.67 | mm | 0.015 | printed | Various data of Numerical Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.03 | printed | Various data of Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The table was read by an AI from the text of the patent and traced before it was taken.

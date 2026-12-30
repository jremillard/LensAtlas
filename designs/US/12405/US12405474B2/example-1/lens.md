# Headset eyepiece, 2 elements, 16.76 mm

- lens: US12405474B2/example-1
- source: US12405474B2
- example: Numerical Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.76
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and image display
apparatus". It has 2 elements and five aspheric surfaces. The focal length is 16.76 mm, with a half
field of 45 degrees. The light is reflected twice between a half mirror and a polarizing mirror, so
the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- Aperture: 4 mm diameter at the stop.
- Half field: 45 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14 | air | pupil of the eye, stop |
| 2 | even asphere | -39.352 | 2 | 1.661 / 20.4 | element 1 |
| 3 | even asphere | -66.497 | 1.89 | air |  |
| 4 | sphere | infinity | 7.83 | 1.492 / 57.4 | element 2 |
| 5 | even asphere | -39.361 | -7.83 | mirror | half mirror or reflecting polarizer |
| 6 | sphere | infinity | -1.89 | air |  |
| 7 | even asphere | -66.497 | 1.89 | mirror | half mirror or reflecting polarizer |
| 8 | sphere | infinity | 7.83 | 1.492 / 57.4 | element 2, passed again |
| 9 | even asphere | -39.361 | 1.45 | air |  |
| 10 | sphere | infinity | 0.7 | 1.51633 / 64.1 | plane plate |
| 11 | sphere | infinity | 0 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.48059E-07 | -3.09602E-08 | -1.86005E-10 | 0 |
| 3 | 0 | 1.1042E-05 | -1.23159E-08 | 0 | 0 |
| 5 | -1.13788 | -1.09601E-06 | -1.7515E-10 | -2.63639E-12 | 4.72911E-15 |
| 7 | 0 | 1.1042E-05 | -1.23159E-08 | 0 | 0 |
| 9 | -1.13788 | -1.09601E-06 | -1.7515E-10 | -2.63639E-12 | 4.72911E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.76 | mm | 0.015 | printed | Various data of Numerical Example 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at -2000 mm | 0 | mm | 0.03 | printed | Various data of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The picture stands at -0.5 dioptres, 2000 mm in front of the eye. The table runs away from the
  eye, so the light starts as if it went toward a point 2000 mm behind the pupil; the object
  distance is negative. With it the image falls on the display.
- The table was read by an AI from the text of the patent and traced before it was taken.

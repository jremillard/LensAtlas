# Headset eyepiece, 2 elements, 21.09 mm

- lens: US12405474B2/example-4
- source: US12405474B2
- example: Numerical Example 4, in text.md
- type: headset eyepiece
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.09
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and image display
apparatus". It has 2 elements and eight aspheric surfaces. The focal length is 21.09 mm, with a half
field of 50 degrees. The light is reflected twice between a half mirror and a polarizing mirror, so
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
- Half field: 50 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | -36.1989 | 4 | 1.68 / 19.4 | element 1, Fresnel surface |
| 3 | even asphere | -60.519 | 2.21 | air |  |
| 4 | even asphere | -111.765 | 8.5 | 1.544 / 56 | element 2 |
| 5 | even asphere | -42.395 | -8.5 | mirror | half mirror or reflecting polarizer |
| 6 | even asphere | -111.765 | -2.21 | air |  |
| 7 | even asphere | -60.519 | 2.21 | mirror | half mirror or reflecting polarizer |
| 8 | even asphere | -111.765 | 8.5 | 1.544 / 56 | element 2, passed again |
| 9 | even asphere | -42.395 | 4.59 | air |  |
| 10 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 11 | sphere | infinity | 0 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.55719 | -3.7581E-06 | -1.18256E-08 | -1.19864E-11 | 0 |
| 3 | 0 | 6.66609E-06 | -2.61379E-09 | 0 | 0 |
| 4 | 0 | 6.50527E-07 | 0 | 0 | 0 |
| 5 | -5.55719 | -8.32895E-06 | 7.90557E-09 | -7.9573E-12 | 4.08906E-15 |
| 6 | 0 | 6.50527E-07 | 0 | 0 | 0 |
| 7 | 0 | 6.66609E-06 | -2.61379E-09 | 0 | 0 |
| 8 | 0 | 6.50527E-07 | 0 | 0 | 0 |
| 9 | -5.55719 | -8.32895E-06 | 7.90557E-09 | -7.9573E-12 | 4.08906E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.09 | mm | 0.015 | printed | Various data of Numerical Example 4 in text.md |
| bf | paraxial image distance from the last surface of the table | object at -2000 mm | 0 | mm | 0.03 | printed | Various data of Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The picture stands at -0.5 dioptres, 2000 mm in front of the eye. The table runs away from the
  eye, so the light starts as if it went toward a point 2000 mm behind the pupil; the object
  distance is negative. With it the image falls on the display.
- Surface 2 is a Fresnel surface on a flat base. The radius and the aspheric terms are those of the
  curve that gives the slopes; the surface itself is flat.
- The table was read by an AI from the text of the patent and traced before it was taken.

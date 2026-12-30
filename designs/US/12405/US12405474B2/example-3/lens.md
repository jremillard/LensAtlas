# Headset eyepiece, 3 elements, 16.03 mm

- lens: US12405474B2/example-3
- source: US12405474B2
- example: Numerical Example 3, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.03
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and image display
apparatus". It has 3 elements and six aspheric surfaces. The focal length is 16.03 mm, with a half
field of 40 degrees. The light is reflected twice between a half mirror and a polarizing mirror, so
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
- Half field: 40 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14 | air | pupil of the eye, stop |
| 2 | even asphere | -29.873 | 2 | 1.492 / 57.4 | element 1 |
| 3 | even asphere | -48.736 | 1.59 | air |  |
| 4 | sphere | infinity | 6.04 | 1.544 / 56 | element 2 |
| 5 | even asphere | -34.597 | -6.04 | mirror | half mirror or reflecting polarizer |
| 6 | sphere | infinity | -1.59 | air |  |
| 7 | even asphere | -48.736 | 1.59 | mirror | half mirror or reflecting polarizer |
| 8 | sphere | infinity | 6.04 | 1.544 / 56 | element 2, passed again |
| 9 | even asphere | -34.597 | 2.5 | 1.642 / 22 | element 3 |
| 10 | even asphere | 45.784 | 1.31 | air |  |
| 11 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 12 | sphere | infinity | 0 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.46505E-07 | -7.96364E-08 | -6.5931E-10 | 0 |
| 3 | 0 | 2.29647E-05 | -3.00982E-08 | 0 | 0 |
| 5 | -5.6676 | -1.39953E-05 | 2.42032E-08 | -4.77856E-11 | 4.84425E-14 |
| 7 | 0 | 2.29647E-05 | -3.00982E-08 | 0 | 0 |
| 9 | -5.6676 | -1.39953E-05 | 2.42032E-08 | -4.77856E-11 | 4.84425E-14 |
| 10 | 0 | -3.14198E-04 | 2.11563E-06 | -5.53991E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.03 | mm | 0.015 | printed | Various data of Numerical Example 3 in text.md |
| bf | paraxial image distance from the last surface of the table | object at -2000 mm | 0 | mm | 0.03 | printed | Various data of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The picture stands at -0.5 dioptres, 2000 mm in front of the eye. The table runs away from the
  eye, so the light starts as if it went toward a point 2000 mm behind the pupil; the object
  distance is negative. With it the image falls on the display.
- A6 of surface 5 is +2.42032E-08, as for surface 9, which is the same face. The text prints it
  without the sign "=" and with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.

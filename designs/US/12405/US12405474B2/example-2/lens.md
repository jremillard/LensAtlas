# Headset eyepiece, 3 elements, 17.51 mm

- lens: US12405474B2/example-2
- source: US12405474B2
- example: Numerical Example 2, in text.md
- type: headset eyepiece
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.51
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and image display
apparatus". It has 3 elements and seven aspheric surfaces. The focal length is 17.51 mm, with a half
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
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13 | air | pupil of the eye, stop |
| 2 | even asphere | -126.777 | 2 | 1.635 / 23.9 | element 1 |
| 3 | sphere | infinity | 2.58 | air |  |
| 4 | even asphere | 142.148 | 7.13 | 1.544 / 56 | element 2 |
| 5 | even asphere | -58.915 | -7.13 | mirror | half mirror or reflecting polarizer |
| 6 | even asphere | 142.148 | -2.58 | air |  |
| 7 | sphere | infinity | 2.58 | mirror | half mirror or reflecting polarizer |
| 8 | even asphere | 142.148 | 7.13 | 1.544 / 56 | element 2, passed again |
| 9 | even asphere | -58.915 | 2.5 | 1.607 / 27 | element 3 |
| 10 | even asphere | 933.545 | 1.84 | air |  |
| 11 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 12 | sphere | infinity | 0 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.94169E-05 | 4.86428E-08 | -2.17267E-10 | 0 |
| 4 | 0 | 2.05745E-05 | -6.92001E-08 | 0 | 0 |
| 5 | -16.3982 | -6.66421E-06 | 2.06294E-08 | -7.47409E-11 | 4.55146E-14 |
| 6 | 0 | 2.05745E-05 | -6.92001E-08 | 0 | 0 |
| 8 | 0 | 2.05745E-05 | -6.92001E-08 | 0 | 0 |
| 9 | -16.3982 | -6.66421E-06 | 2.06294E-08 | -7.47409E-11 | 4.55146E-14 |
| 10 | 0 | -5.94358E-05 | 1.30329E-07 | -1.52999E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.51 | mm | 0.015 | printed | Various data of Numerical Example 2 in text.md |
| bf | paraxial image distance from the last surface of the table | object at -2000 mm | 0 | mm | 0.03 | printed | Various data of Numerical Example 2 in text.md |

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

# Headset eyepiece, 2 elements, 15.908 mm

- lens: US12674978B2/comparative-example
- source: US12674978B2
- example: Comparative Example, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.908
- f_number: not given
- half_field_deg: 50.021
- wavelength_um: 0.53
- reading: AI

## Description

A headset eyepiece by Canon Kabushiki Kaisha from the patent "Optical system and display apparatus".
It has 2 elements and five aspheric surfaces. The focal length is 15.908 mm, with a half field of
50.021 degrees. The light is reflected twice between a half mirror and a reflective polarizer, so
the eyepiece is short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm), although the lens is made for the wavelength above.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -1612 from surface 1.
- Stop: surface 1.
- Aperture: 6 mm diameter at the stop.
- Half field: 50.021 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12 | air | pupil of the eye, stop |
| 2 | even asphere | 414.2717 | 2.635 | 1.6355 / 23.9 | element 1 |
| 3 | even asphere | -111.1267 | 1.912 | air |  |
| 4 | sphere | infinity | 6.5 | 1.5439 / 56 | element 2 |
| 5 | even asphere | -46.6652 | -6.5 | mirror | half mirror or reflecting polarizer |
| 6 | sphere | infinity | -1.912 | air |  |
| 7 | even asphere | -111.1267 | 1.912 | mirror | half mirror or reflecting polarizer |
| 8 | sphere | infinity | 6.5 | 1.5439 / 56 | element 2, passed again |
| 9 | even asphere | -46.6652 | 1.545 | air |  |
| 10 | sphere | infinity | 0.281 | 1.4917 / 57.4 | plane plate |
| 11 | sphere | infinity | 0.7 | 1.5168 / 64.2 | plane plate |
| 12 | sphere | infinity | 0 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.83587E-06 | -5.07475E-09 | -1.36718E-10 | 0 |
| 3 | 0 | 1.18732E-05 | -1.1717E-08 | 0 | 0 |
| 5 | -0.955407 | 9.08921E-08 | 5.01351E-09 | -2.17939E-11 | 2.09274E-14 |
| 7 | 0 | 1.18732E-05 | -1.1717E-08 | 0 | 0 |
| 9 | -0.955407 | 9.08921E-08 | 5.01351E-09 | -2.17939E-11 | 2.09274E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.908 | mm | 0.063632 | printed | the data of Comparative Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The two mirrors are met at
  the surfaces with the material "mirror"; in front of and behind them the light goes through the
  same faces, which are listed again.
- The picture stands 1612 mm in front of the eye. The table runs away from the eye, so the light
  starts as if it went toward a point 1612 mm behind the pupil; the object distance is negative.
- The text says that the design wavelength of the grating is 530 nm. The indices are for the d line,
  which makes the focal length about 0.3 % longer than printed.
- The image height is printed as 11.553 mm. A ray through the middle of the pupil at 50.021 degrees
  lands at 11.62 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.

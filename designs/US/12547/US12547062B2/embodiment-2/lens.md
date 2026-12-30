# Projection lens with intermediate picture and concave mirror, 125 times

- lens: US12547062B2/embodiment-2
- source: US12547062B2
- example: Embodiment 2, tables 5 to 8 in text.md
- type: projection lens with mirror
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 125
- numerical_aperture: 0.2
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for very short distances, traced from the liquid crystal display to the screen. A
lens group makes a small real picture inside a block of plastic. The block turns the light by 90
degrees; a concave mirror behind it throws the picture onto the screen. By Seiko Epson Corporation,
from the patent "Optical system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: object heights up to 9.67.
- Image: surface 35, the screen, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | prism that joins the colors |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 30 | 9.6 | 1.496999 / 81.55 |  |
| 4 | sphere | -65 | 0.4 | air |  |
| 5 | sphere | 29 | 7.6 | 1.48749 / 70.24 |  |
| 6 | sphere | -78 | 1.2 | 1.805181 / 25.43 | cemented |
| 7 | sphere | 95 | 0.4 | air |  |
| 8 | sphere | 23.6 | 10.5 | 1.51633 / 64.14 |  |
| 9 | sphere | -18.3 | 1.2 | 1.903658 / 31.32 | cemented |
| 10 | sphere | 46 | 0.964539 | air |  |
| 11 | even asphere | 21.71241 | 1.4 | 1.58913 / 61.15 |  |
| 12 | even asphere | 13.91712 | 0.5 | air |  |
| 13 | sphere | 19.66 | 4 | 1.48749 / 70.24 |  |
| 14 | sphere | 260 | 2.5 | air |  |
| 15 | sphere | infinity | 2.089661 | air | stop |
| 16 | sphere | 27.7 | 4.2 | 1.84666 / 23.78 |  |
| 17 | sphere | -78 | 2.151218 | air |  |
| 18 | even asphere | 77.68045 | 1.8 | 1.743198 / 49.3 |  |
| 19 | even asphere | 15.64096 | 3.32697 | air |  |
| 20 | sphere | infinity | 1.58494 | air |  |
| 21 | sphere | 194 | 3.2 | 1.647689 / 33.79 |  |
| 22 | sphere | -292 | 13.749192 | air |  |
| 23 | sphere | 77.6 | 11 | 1.620041 / 36.26 |  |
| 24 | sphere | -32 | 2 | 1.805181 / 25.43 | cemented |
| 25 | sphere | -152.5 | 18.160002 | air |  |
| 26 | sphere | 47.4 | 17 | 1.581439 / 40.75 |  |
| 27 | sphere | -196 | 2 | 1.805181 / 25.43 | cemented |
| 28 | sphere | 76 | 11.661272 | air |  |
| 29 | even asphere | 4309.39295 | 2.8 | 1.531131 / 55.75 |  |
| 30 | even asphere | 34.15409 | 11.211681 | air |  |
| 31 | sphere | infinity | 10 | air |  |
| 32 | even asphere | 313.53737 | 69 | 1.531131 / 55.75 | plastic block, front face |
| 33 | even asphere | -19040.67849 | 70 | air | plastic block, rear face |
| 34 | even asphere | -63.27787 | -501 | mirror | concave mirror |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 1.568 | -3.529091E-04 | 1.857039E-06 | -4.616195E-09 | 0 | 0 | 0 |
| 12 | -1.3 | -2.989935E-04 | 2.247788E-06 | -8.694758E-09 | 1.514578E-11 | 0 | 0 |
| 18 | -1 | -1.132643E-04 | 0 | 0 | 0 | 0 | 0 |
| 19 | -0.88 | -8.464936E-05 | 1.292515E-07 | 3.109839E-11 | 0 | 0 | 0 |
| 29 | 90 | 1.946184E-05 | -3.421317E-08 | 4.344816E-11 | -3.071711E-14 | 9.210641E-18 | 0 |
| 30 | 0 | -5.220573E-06 | -3.911385E-09 | -1.18385E-12 | 1.189918E-14 | -1.44075E-17 | 4.539799E-21 |
| 32 | -305.4475 | -3.393991E-06 | 6.733864E-10 | -9.366763E-13 | 0 | 0 | 0 |
| 33 | -0.5 | -2.707534E-07 | 9.732092E-12 | -5.614726E-15 | -1.622204E-18 | 3.79798E-22 | -4.501296E-26 |
| 34 | -1 | 1.582381E-07 | -3.754637E-11 | 1.909969E-15 | 5.570042E-19 | -1.578769E-22 | 1.341184E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the picture on the screen | ray through the middle of the stop from the object height 9.67 | 1209.138 | mm | 3 | printed | Embodiment 2, tables 5 to 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number above is the one at the display, numerical aperture 0.2.
- Field: on one side of the axis only.
- A flat mirror at 45 degrees inside the plastic block folds the axis. The table here is
  straightened: the flat mirror is left out, the glass before and behind it is one thickness, and
  all signs behind the fold are turned.
- Beams with a numerical aperture of 0.2 from the object heights 1.67, 3.67, 5.67, 7.67, 9.67 meet
  within 0.15, 0.14, 0.14, 0.12, 0.21 (rms) on the screen, 125 times larger than the object.
- The table prints 1209.138 as the half size of the picture, which is that of the outermost printed
  ray.
- The paraxial image does not lie on the screen. The aspheres make the picture sharp only away from
  the axis, where the display lies.
- Surface 33, the flat mirror, is marked as an asphere with a radius of -103885.777, K = 680000 and
  terms such as A6 = -3.6E-07 and A10 = -3.8E-07. With these terms the mirror would be useless a few
  millimeters from its middle; the text calls it a plane mirror. It is taken as flat, and the beams
  are then as sharp as in embodiment 1.
- The table was read by an AI from the text of the patent and traced before it was taken.

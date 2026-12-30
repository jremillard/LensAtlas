# Rear projection lens with two curved mirrors, 10 lens elements

- lens: US7957078B2/embodiment-1
- source: US7957078B2
- example: Table 1 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection system by Seiko Epson for a flat rear projection television. 10 lens elements throw the
picture onto a concave aspheric mirror, which sends it back to a second curved mirror near the last
lens and from there to the screen. This gives a very wide angle in a small depth. The rows run from
the display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | prism, glass block |
| 2 | sphere | infinity | 6 | air |  |
| 3 | sphere | infinity | 7 | 1.53172 / 48.84 | element 1 |
| 4 | sphere | -32.444 | 0.2 | air |  |
| 5 | sphere | 30.025 | 8 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -68.297 | 0.1 | air |  |
| 7 | sphere | 21.238 | 4.5 | 1.48749 / 70.44 | element 3 |
| 8 | sphere | 69.618 | 4.715 | air |  |
| 9 | sphere | -29.423 | 1.2 | 1.84666 / 23.78 | element 4 |
| 10 | sphere | 20.727 | 10.39 | air |  |
| 11 | sphere | infinity | 3 | air | stop |
| 12 | even asphere | 49.79 | 5.2 | 1.54814 / 45.82 | element 5 |
| 13 | even asphere | -17.122 | 1.269 | air |  |
| 14 | sphere | -41.162 | 1.4 | 1.80611 / 40.73 | element 6 |
| 15 | sphere | -75.319 | 40.718 | air |  |
| 16 | sphere | 37.349 | 7 | 1.67003 / 47.2 | element 7 |
| 17 | sphere | -851.389 | 7.985 | air |  |
| 18 | sphere | -24.367 | 1.8 | 1.80518 / 25.46 | element 8 |
| 19 | sphere | -49.195 | 4.561 | air |  |
| 20 | even asphere | -23.107 | 2 | 1.53116 / 56.05 | element 9 |
| 21 | even asphere | 125.422 | 20.213 | air |  |
| 22 | sphere | -126.03 | 4 | 1.5168 / 64.2 | element 10 |
| 23 | sphere | -91.621 | 50 | air |  |
| 24 | even asphere | -54.765 | -50 | mirror | first curved mirror |
| 25 | sphere | -91.621 | -4 | 1.5168 / 64.2 | the last lens again, on the way back |
| 26 | sphere | -126.03 | 4 | mirror | second curved mirror, on the back of the last lens |
| 27 | sphere | -91.621 | 700 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -6.53174E-06 | -1.43929E-08 | 3.91225E-11 | 0 | 0 |
| 13 | -0.714101 | -6.83594E-08 | -1.67489E-08 | 0 | 0 | 0 |
| 20 | -1 | 4.70249E-05 | -1.26636E-07 | 2.36198E-10 | -2.19681E-13 | 8.69392E-17 |
| 21 | -1 | -2.58294E-05 | -1.27087E-08 | 2.78096E-11 | 0 | 0 |
| 24 | -0.505675 | 1.72731E-07 | -2.4204E-10 | 2.6525E-13 | -1.93582E-16 | 5.13394E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_FL | absolute value of the focal length of the whole system, divided by the focal length of the lenses before the first mirror |  | 0.312 |  | 0.002 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays were traced from the display to the screen. The picture is sharp over the whole field,
  the magnification is 125 everywhere to 0.2 % for heights of 1 to 11 mm on the display, and the
  focal length ratio of condition 1 comes out as printed.
- Surface 24, conic constant: the patent prints -5.05675E-00, used is -0.505675, ten times less.
  With the printed value the magnification falls from 120 to 31 over the field and the picture is
  not sharp. The odd exponent -00 shows that something is wrong there.
- Index of the last lens on the way back: the patent prints 1.15680, two digits exchanged. Used is
  1.5168, as for the same lens on the way out.
- Height and size of the display are not printed.
- A real projector uses only the part of the field on one side of the axis, so the mirrors are cut.
- The table was read by an AI from the text of the patent and traced before it was taken.

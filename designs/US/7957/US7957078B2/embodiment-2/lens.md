# Rear projection lens with two curved mirrors, 10 lens elements

- lens: US7957078B2/embodiment-2
- source: US7957078B2
- example: Table 3 in text.md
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
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | prism, glass block |
| 2 | sphere | infinity | 6 | air |  |
| 3 | even asphere | 34.646 | 7.742 | 1.48749 / 70.44 | element 1 |
| 4 | sphere | -45.524 | 0.2 | air |  |
| 5 | sphere | 30.814 | 6 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -83.429 | 0.441 | air |  |
| 7 | sphere | 33.22 | 3.2 | 1.48749 / 70.44 | element 3 |
| 8 | sphere | 4475.467 | 3.713 | air |  |
| 9 | sphere | -33.516 | 1.2 | 1.84666 / 23.78 | element 4 |
| 10 | sphere | 21.32 | 10.852 | air |  |
| 11 | even asphere | 44.467 | 5 | 1.58144 / 40.89 | element 5 |
| 12 | even asphere | -19.115 | 0.1 | air |  |
| 13 | sphere | infinity | 10 | air | stop |
| 14 | sphere | 87.432 | 1.4 | 1.62041 / 60.34 | element 6 |
| 15 | sphere | 28.352 | 33.372 | air |  |
| 16 | sphere | 40.182 | 8 | 1.835 / 42.98 | element 7 |
| 17 | sphere | 417.603 | 6.7 | air |  |
| 18 | sphere | -48.631 | 2.5 | 1.80518 / 25.46 | element 8 |
| 19 | sphere | 2158.25 | 5.387 | air |  |
| 20 | even asphere | -59.481 | 3 | 1.53116 / 56.05 | element 9 |
| 21 | even asphere | 46.782 | 16.894 | air |  |
| 22 | sphere | infinity | 4 | 1.5168 / 64.2 | element 10 |
| 23 | sphere | -199.543 | 55 | air |  |
| 24 | even asphere | -62.218 | -55 | mirror | first curved mirror |
| 25 | sphere | -199.543 | 750 | mirror | second curved mirror |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.62611E-05 | 8.25232E-09 | -9.50332E-12 | 0 | 0 |
| 11 | 0 | -1.3422E-05 | -2.17122E-10 | 5.0602E-11 | 0 | 0 |
| 12 | -0.824172 | -3.94007E-06 | -2.197E-08 | 0 | 0 | 0 |
| 20 | -1 | 3.43174E-05 | -5.68307E-08 | 3.26772E-11 | -1.32439E-14 | -2.92802E-18 |
| 21 | -1 | -1.30698E-05 | 1.15533E-08 | -7.58439E-11 | 1.0543E-13 | -5.5059E-17 |
| 24 | -0.404298 | -1.89607E-08 | 7.46391E-11 | -7.145E-14 | 2.11869E-17 | -1.8283E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_FL | absolute value of the focal length of the whole system, divided by the focal length of the lenses before the first mirror |  | 0.367 |  | 0.002 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays were traced from the display to the screen. The picture is sharp over the whole field,
  the magnification is 125 everywhere to 0.2 % for heights of 1 to 11 mm on the display, and the
  focal length ratio of condition 1 comes out as printed.
- Surface 24, conic constant: the patent prints -4.04298E-00, used is -0.404298, ten times less.
  With the printed value the magnification falls from 120 to 39 over the field and the picture is
  not sharp. The odd exponent -00 shows that something is wrong there.
- Surface 12, conic constant: the patent prints -8.24172E+00, used is -0.824172, ten times less.
  Then the blur over the field falls by a factor of 200.
- Height and size of the display are not printed.
- A real projector uses only the part of the field on one side of the axis, so the mirrors are cut.
- The table was read by an AI from the text of the patent and traced before it was taken.

# Rear projection lens with two curved mirrors, 9 lens elements

- lens: US7957078B2/embodiment-3
- source: US7957078B2
- example: Table 5 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection system by Seiko Epson for a flat rear projection television. 9 lens elements throw the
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
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.75 | 1.51633 / 64.14 | prism, glass block |
| 2 | sphere | infinity | 6 | air |  |
| 3 | sphere | 122.6 | 6.2 | 1.6968 / 55.46 | element 1 |
| 4 | sphere | -44.762 | 0.25 | 1.5138 / 52.97 | element 2 |
| 5 | even asphere | -35.81 | 0.2 | air |  |
| 6 | sphere | 57.282 | 6.8 | 1.497 / 81.54 | element 3 |
| 7 | sphere | -45.696 | 0.1 | air |  |
| 8 | sphere | 80 | 7 | 1.48749 / 70.44 | element 4 |
| 9 | sphere | -22.188 | 1.6 | 1.84666 / 23.78 | element 5 |
| 10 | sphere | 47.103 | 11.633 | air |  |
| 11 | sphere | -108.333 | 3 | 1.80518 / 25.46 | element 6 |
| 12 | sphere | -26.224 | 12 | air |  |
| 13 | sphere | infinity | 32.572 | air | stop |
| 14 | sphere | 37.665 | 6.5 | 1.53172 / 48.84 | element 7 |
| 15 | sphere | infinity | 9.569 | air |  |
| 16 | sphere | -22.984 | 2.5 | 1.80518 / 25.46 | element 8 |
| 17 | sphere | -40.072 | 2.326 | air |  |
| 18 | even asphere | -40.424 | 3 | 1.53116 / 56.05 | element 9 |
| 19 | even asphere | 117.195 | 80 | air |  |
| 20 | even asphere | -59.377 | -50 | mirror | first curved mirror |
| 21 | sphere | -398.379 | 750 | mirror | second curved mirror |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1.02339 | 7.42537E-06 | 2E-09 | 0 | 0 | 0 |
| 18 | -1 | 8.77205E-06 | -8.86098E-09 | 2.51742E-11 | -6.63065E-14 | 4.18499E-17 |
| 19 | -1 | -2.46976E-05 | 1.68498E-08 | -4.95361E-11 | 7.83836E-14 | -6.30139E-17 |
| 20 | -0.552675 | 6.80588E-08 | -8.2635E-11 | 4.98416E-14 | -2.65492E-17 | 4.31562E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| F_FL | absolute value of the focal length of the whole system, divided by the focal length of the lenses before the first mirror |  | 0.369 |  | 0.002 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays were traced from the display to the screen. The picture is sharp over the whole field,
  the magnification is 125 everywhere to 0.2 % for heights of 1 to 11 mm on the display, and the
  focal length ratio of condition 1 comes out as printed.
- Index of the fourth lens (surface 8): the patent prints 1.47849 with Abbe number 70.44, two digits
  exchanged. Used is 1.48749, as for the same glass in embodiments 1 and 2. Then the picture is
  sharp and the magnification is 125 as in the other two.
- Height and size of the display are not printed.
- A real projector uses only the part of the field on one side of the axis, so the mirrors are cut.
- The table was read by an AI from the text of the patent and traced before it was taken.

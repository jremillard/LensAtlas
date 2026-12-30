# Viewfinder, 6 plastic lenses, 5 aspheric surfaces

- lens: US4526444A/table-1
- source: US4526444A
- example: constructional data in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Polaroid with six lenses of plastic. The first four form a picture of the scene
inside the finder, the last two let the eye look at it. Mirrors between the lenses fold the way of
the light four times and turn the picture upright; they are left out here. All lengths are for a
focal length of 1 of the first four lenses together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5. The text says that the stop is preferably close to this surface.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5959 | 0.0854 | 1.4917 / 57.2 | element 1 |
| 2 | 0.5463 | 0.2136 | air | asphere |
| 3 | 1.2433 | 0.0854 | 1.4917 / 57.2 | element 2 |
| 4 | 0.7212 | 2.0962 | air | asphere |
| 5 | -3.2708 | 0.0854 | 1.4917 / 57.2 | element 3, asphere |
| 6 | -2.1673 | 0.0142 | air |  |
| 7 | -891.8444 | 0.0854 | 1.4917 / 57.2 | element 4 |
| 8 | -0.9827 | 4.3788 | air |  |
| 9 | infinity | 0.2534 | 1.4917 / 57.2 | element 5 |
| 10 | -2.079 | 1.237 | air | asphere |
| 11 | 1.6637 | 0.308 | 1.4917 / 57.2 | element 6, asphere |
| 12 | -4.5623 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 |
|---|---|---|---|---|
| 2 | -2.0596 | 0 | 0 | 0 |
| 4 | 0 | 1.3122E+00 | 0 | 0 |
| 5 | 0 | -1.6966E-01 | -3.3069E-02 | 0 |
| 10 | 0 | 0 | 0 | -9.3215E-02 |
| 11 | 0 | -4.3989E-02 | -3.0754E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of elements 1 to 4 |  | 1 | mm | 0.004 | printed | constructional data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the asphere is an image in the text. The text names a conic constant K and the
  coefficients beta, gamma, delta and epsilon. They are used here as K and the terms of the height
  to the power 4, 6, 8 and 10. With them the light leaves the finder parallel within 3 minutes of
  arc, without them the edge of the bundle is off by 109 minutes, so the reading is right.
- The text breaks the powers of ten of surfaces 5, 10 and 11 into separate lines. They were put
  together in the printed order: beta -1.6966E-01 and -4.3989E-02, gamma -3.3069E-02 and
  -3.0754E-03, epsilon -9.3215E-02.
- The light bundle leaves nearly parallel; the focal length of the whole finder has no meaning.
- US4545655A prints the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.

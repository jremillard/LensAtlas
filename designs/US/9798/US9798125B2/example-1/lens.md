# Projection system with a curved mirror, 12 lenses, f/1.8

- lens: US9798125B2/example-1
- source: US9798125B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.709
- f_number: 1.8
- half_field_deg: 73
- numerical_aperture: 0.278
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a wall very close to the projector, by Seiko Epson, from the patent "Projection
optical system and projector". 12 lenses make a real image of the display. A concave aspheric mirror
behind them enlarges it on the screen, 100 to 169 times. 5 surfaces are aspheric. The lenses in the
middle move for focusing. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.278.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness behind the mirror.

| position | d17 | d19 | d22 | d24 | d25 |
|---|---|---|---|---|---|
| 1 | 11.1011 | 3.4586 | 12.0625 | 117.6929 | -501 |
| 2 | 11.0121 | 1.5 | 13.8356 | 117.9674 | -408.8256 |
| 3 | 11.3007 | 5.4505 | 10.1774 | 117.3866 | -666.7629 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.97 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 43.564 | 8.2 | 1.61800 / 63.33 |  |
| 4 | sphere | -40.412 | 0.2 | air |  |
| 5 | sphere | 46.11 | 7 | 1.49700 / 81.54 |  |
| 6 | sphere | -26.518 | 1.2 | 1.90366 / 31.31 |  |
| 7 | sphere | -81.382 | 0.2 | air |  |
| 8 | sphere | 29.954 | 5 | 1.48749 / 70.24 |  |
| 9 | sphere | -32.009 | 1.2 | 1.90366 / 31.31 |  |
| 10 | sphere | 26.176 | 1.071 | air |  |
| 11 | sphere | 19.093 | 3.6 | 1.53172 / 48.84 |  |
| 12 | sphere | -845.915 | 10 | air |  |
| 13 | sphere | infinity | 0.1 | air | stop |
| 14 | sphere | 25.212 | 3 | 1.84666 / 23.78 |  |
| 15 | sphere | -334.286 | 3.844 | air |  |
| 16 | even asphere | -74.924 | 1.2 | 1.83220 / 40.10 |  |
| 17 | even asphere | 21.528 | d17 | air |  |
| 18 | sphere | 196.447 | 5.6 | 1.85478 / 24.80 |  |
| 19 | sphere | -50.587 | d19 | air |  |
| 20 | sphere | 72.126 | 12 | 1.48749 / 70.24 |  |
| 21 | sphere | -32.404 | 2 | 1.84666 / 23.78 |  |
| 22 | sphere | -216.256 | d22 | air |  |
| 23 | even asphere | -37.853 | 2.8 | 1.53116 / 56.04 |  |
| 24 | even asphere | 44.599 | d24 | air |  |
| 25 | even asphere | -58.263 | d25 | mirror |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 16 | -1 | -4.6894E-05 | -2.733E-07 | 1.6516E-09 | 0 | 0 | 0 |
| 17 | -0.203 | -1.3556E-05 | -3.5274E-07 | 3.1715E-09 | -1.1549E-11 | 0 | 0 |
| 23 | -9.0272 | -1.1037E-05 | 1.3936E-08 | 2.4229E-12 | -3.3407E-14 | 3.0516E-18 | 0 |
| 24 | 0 | -3.0151E-05 | 3.9325E-08 | -5.9215E-11 | 5.8291E-14 | -4.0833E-17 | 1.1283E-20 |
| 25 | -0.9579 | 5.9066E-08 | 3.3754E-11 | -4.3046E-14 | 1.4013E-17 | -2.2285E-21 | 1.3575E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 3.709 | mm | 0.0148 | printed | Table 1 |
| m_1 | magnification, absolute value | position 1 | 125 |  | 2 | printed | Table 3 |
| m_2 | magnification, absolute value | position 2 | 100 |  | 1.6 | printed | Table 3 |
| m_3 | magnification, absolute value | position 3 | 169 |  | 2.7 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints a half angle of view of 73 degrees and no size of the display. A ray that leaves
  the display parallel to the axis at a height of 11.7 mm goes to the screen at this angle, so this
  height is used as the edge of the display.
- Between the lenses and the mirror lies a real image of the display. A usual sign rule makes the
  focal length of the whole system negative. The patent prints its absolute value.
- The table prints the magnifications as whole numbers; they are off by up to 1.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.

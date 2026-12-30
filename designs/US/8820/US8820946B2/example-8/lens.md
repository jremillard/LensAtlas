# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-8
- source: US8820946B2
- example: Example 8, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Fujifilm, from the patent "Projection
optical system and projection display apparatus". 13 lenses make a real image of the display. A
curved aspheric mirror behind them enlarges it on the screen. All surfaces share one axis, and the
display lies beside it. The table runs from the display to the screen. It gives 3 distances of the
screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d13 | d15 | d21 | d26 |
|---|---|---|---|---|
| 1 | 6.5556 | 2.8441 | 14.0285 | -490 |
| 2 | 6.6403 | 2.8392 | 13.9487 | -532 |
| 3 | 7.0132 | 2.8238 | 13.5911 | -780 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5516 | air |  |
| 3 | sphere | 37.5654 | 9.6529 | 1.8052 / 25.42 |  |
| 4 | sphere | -140.9009 | 0.2997 | air |  |
| 5 | even asphere | 94.0477 | 3.499 | 1.491 / 57.58 |  |
| 6 | even asphere | 157.2247 | 0.2991 | air |  |
| 7 | sphere | 48.2456 | 1.499 | 1.6668 / 33.05 |  |
| 8 | sphere | 17.7227 | 13.6953 | 1.497 / 81.54 |  |
| 9 | sphere | -42.6431 | 0.1991 | air |  |
| 10 | sphere | -173.3843 | 7.9532 | 1.6516 / 58.55 |  |
| 11 | sphere | -17.133 | 1.2491 | 1.7552 / 27.51 |  |
| 12 | sphere | 46.4624 | 7.18 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 50.2323 | 6.234 | 1.6516 / 58.55 |  |
| 15 | sphere | -35.7367 | d15 | air |  |
| 16 | sphere | 45.8301 | 8.7606 | 1.5174 / 52.43 |  |
| 17 | sphere | -20.1168 | 1.3991 | 1.6935 / 50.81 |  |
| 18 | sphere | 25.727 | 8.9218 | air |  |
| 19 | sphere | -17.5715 | 1.609 | 1.5638 / 60.67 |  |
| 20 | sphere | -120.3698 | 7.8529 | 1.8052 / 25.42 |  |
| 21 | sphere | -25.6878 | d21 | air |  |
| 22 | even asphere | -12.5629 | 7.9994 | 1.491 / 57.58 |  |
| 23 | even asphere | -11.7019 | 15.6597 | air |  |
| 24 | even asphere | -18.3154 | 5.9991 | 1.491 / 57.58 |  |
| 25 | even asphere | -281.7641 | 60.7054 | air |  |
| 26 | even asphere | 110.632 | d26 | mirror |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -60.3784 | -2.22508E-06 | 1.7487E-06 | -6.01991E-10 | -2.52906E-09 | -3.78066E-10 | -2.3797E-11 | -1.11444E-12 | -1.91942E-14 | 8.32393E-16 | 1.04058E-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 63.229 | -1.36196E-05 | 5.71872E-06 | 3.05717E-07 | -3.50369E-09 | -4.04763E-10 | -3.09209E-11 | -1.28664E-12 | -7.24375E-14 | -1.65024E-15 | 1.29577E-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | -0.763349 | -1.57248E-04 | 3.20068E-05 | 1.87526E-06 | -5.32173E-08 | -2.37259E-09 | 4.18043E-11 | 6.78067E-12 | 2.07871E-13 | -3.16955E-15 | -1.02858E-15 | -8.14525E-18 | -9.38617E-21 | 1.20147E-20 | 1.08441E-21 | 1.0132E-22 | 9.20911E-25 | -2.25974E-26 | -8.41955E-27 |
| 23 | -0.817229 | -2.59491E-04 | 5.97679E-05 | -5.78478E-07 | 6.85354E-10 | 1.03168E-09 | 1.6737E-11 | -2.33491E-13 | -2.26097E-14 | -3.89743E-16 | 1.84334E-17 | -7.8452E-19 | -1.71792E-20 | -6.35368E-23 | 1.23249E-23 | 1.25447E-24 | 4.15341E-26 | 1.00576E-27 | -4.9819E-30 |
| 24 | -3.88635 | -9.31912E-04 | -2.18141E-05 | 2.41939E-07 | 3.76617E-09 | -3.79921E-11 | -7.67634E-13 | 8.65412E-14 | 5.61794E-15 | 2.90174E-16 | 1.06625E-17 | 3.80007E-19 | 1.23794E-20 | 3.5475E-22 | 8.52364E-24 | 8.65942E-26 | -6.83541E-27 | -6.67089E-28 | -4.07045E-29 |
| 25 | -2.11564e+19 | -8.2741E-04 | -1.84343E-05 | 1.32476E-06 | -1.63321E-08 | -4.43158E-10 | -9.36738E-13 | 1.95601E-13 | 6.34753E-15 | 7.31842E-17 | -9.77887E-21 | -6.13164E-20 | -2.29286E-21 | -5.5504E-23 | -6.72635E-25 | 1.19005E-26 | 9.05228E-28 | 2.63818E-29 | 4.0765E-32 |
| 26 | -0.189036 | -1.91571E-05 | -2.12253E-07 | 5.90314E-08 | -2.39126E-09 | 1.80928E-11 | 7.77677E-13 | -1.83695E-14 | 1.03021E-16 | 1.84014E-19 | 1.38262E-20 | -2.34445E-22 | -5.22507E-25 | 4.19083E-27 | 4.01776E-28 | -3.05019E-30 | -2.49765E-32 | 3.50836E-34 | -1.06791E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 76 | printed | Table 8A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -532 | mm | 89 | printed | Table 8A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -780 | mm | 190 | printed | Table 8A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tolerance of the image distance is what a shift of the display by 0.01 mm makes. The picture
  is enlarged about 80 to 130 times, so the paraxial image moves by up to 1.9e+02 mm.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- US8967812B2 prints the same lens for one distance of the screen.
- The patent does not print where the display lies. It was put at surface 1, the front of the glass
  block: there the paraxial image falls on the screen at every printed distance.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

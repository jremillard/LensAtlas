# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-1
- source: US8820946B2
- example: Example 1, in text.md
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

| position | d13 | d15 | d18 | d27 |
|---|---|---|---|---|
| 1 | 8.3076 | 0.5437 | 11.4433 | -490 |
| 2 | 8.4272 | 0.5276 | 11.3398 | -573 |
| 3 | 8.6417 | 0.4985 | 11.1544 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5576 | air |  |
| 3 | sphere | 38.1204 | 10.2898 | 1.8052 / 25.42 |  |
| 4 | sphere | -104.1912 | 0.4006 | air |  |
| 5 | even asphere | 231.1613 | 3.5006 | 1.491 / 57.58 |  |
| 6 | even asphere | 139.9131 | 0.5066 | air |  |
| 7 | sphere | 33.0349 | 1.4509 | 1.6889 / 31.07 |  |
| 8 | sphere | 17.6985 | 13.5331 | 1.497 / 81.54 |  |
| 9 | sphere | -43.1689 | 0.1997 | air |  |
| 10 | sphere | -148.3689 | 7.9447 | 1.6779 / 55.34 |  |
| 11 | sphere | -17.1134 | 1.2004 | 1.8052 / 25.42 |  |
| 12 | sphere | 35.8857 | 5.58 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 61.2724 | 5.7483 | 1.7859 / 44.20 |  |
| 15 | sphere | -35.2129 | d15 | air |  |
| 16 | sphere | 36.4717 | 8.5159 | 1.5955 / 39.24 |  |
| 17 | sphere | -22.6134 | 1.2504 | 1.834 / 37.16 |  |
| 18 | sphere | 26.5447 | d18 | air |  |
| 19 | sphere | -21.2023 | 1.5506 | 1.5163 / 64.14 |  |
| 20 | sphere | -1299.4069 | 2.5899 | air |  |
| 21 | sphere | -63.7842 | 9.1796 | 1.8052 / 25.42 |  |
| 22 | sphere | -25.6386 | 11.0333 | air |  |
| 23 | even asphere | -13.4421 | 6.6884 | 1.491 / 57.58 |  |
| 24 | even asphere | -11.5276 | 12.8589 | air |  |
| 25 | even asphere | -17.7885 | 6.1068 | 1.491 / 57.58 |  |
| 26 | even asphere | -264.3841 | 70.7012 | air |  |
| 27 | even asphere | 105.5115 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -518.118 | -2.02572E-05 | -4.85008E-06 | -2.15724E-08 | 9.74768E-09 | -2.86523E-10 | -3.00427E-11 | -7.73194E-13 | 1.12009E-14 | 2.09139E-15 | -1.06654E-17 | -2.37973E-19 | -1.95328E-20 | -2.26641E-21 | 1.42842E-22 | 0 | 0 | 0 | 0 |
| 6 | 50.3212 | -4.7192E-05 | 5.60668E-06 | 1.05744E-07 | 1.4526E-09 | -3.20172E-11 | -2.98077E-12 | -5.62949E-13 | -1.4076E-13 | -3.6988E-15 | 2.05956E-16 | 9.17336E-19 | 1.6233E-19 | 7.1157E-21 | -9.96147E-22 | 0 | 0 | 0 | 0 |
| 23 | -0.752135 | -8.80375E-05 | 1.57319E-05 | 1.64836E-06 | -1.68939E-08 | -2.32269E-09 | -4.79864E-11 | 4.13562E-12 | 2.02517E-13 | 1.25107E-15 | -7.3267E-16 | 4.36738E-18 | 2.52835E-19 | 4.70681E-21 | -3.69318E-23 | 3.35169E-23 | -1.6129E-24 | -2.50426E-26 | 2.21295E-27 |
| 24 | -0.841005 | -2.6611E-04 | 6.47256E-05 | -7.7805E-07 | -7.59867E-09 | 8.12309E-10 | 1.37898E-11 | -2.11787E-13 | -1.9445E-14 | -2.10435E-16 | 2.6186E-17 | -5.13486E-19 | -7.70995E-21 | 2.68068E-22 | 1.83931E-23 | 1.29543E-24 | 3.74238E-26 | 2.50679E-29 | -6.198E-29 |
| 25 | -3.9684 | -9.03215E-04 | -1.9185E-05 | 3.77324E-07 | 9.54829E-09 | 1.39154E-10 | 3.19468E-12 | 1.23243E-13 | 3.6002E-15 | 1.3112E-16 | 1.7513E-18 | 5.63254E-21 | -1.98584E-21 | -9.04328E-23 | -3.90284E-24 | -1.22258E-25 | -2.63731E-27 | -1.35277E-29 | 4.47096E-30 |
| 26 | -2.11564e+19 | -7.73204E-04 | -2.3433E-05 | 1.68221E-06 | -2.28809E-08 | -4.4967E-10 | 1.0388E-12 | 2.51127E-13 | 6.10172E-15 | 3.06527E-17 | -1.66346E-18 | -9.24817E-20 | -2.45621E-21 | -3.60021E-23 | 3.33498E-25 | 4.1919E-26 | 1.40872E-27 | 2.09071E-29 | -1.04461E-30 |
| 27 | -0.239351 | -2.31355E-05 | -1.27551E-07 | 5.8599E-08 | -2.39509E-09 | 1.80846E-11 | 7.77876E-13 | -1.83675E-14 | 1.03035E-16 | 1.83993E-19 | 1.38247E-20 | -2.34464E-22 | -5.22611E-25 | 4.19015E-27 | 4.01782E-28 | -3.05002E-30 | -2.49744E-32 | 3.50844E-34 | -1.06818E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 1A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 1A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 1A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tolerance of the image distance is what a shift of the display by 0.01 mm makes. The picture
  is enlarged about 80 to 130 times, so the paraxial image moves by up to 2.2e+02 mm.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- US8967812B2 prints the same lens for one distance of the screen.
- The patent does not print where the display lies. It was put at surface 1, the front of the glass
  block: there the paraxial image falls on the screen at every printed distance.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

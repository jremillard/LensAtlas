# Projection system with a curved mirror, 15 lenses

- lens: US8820946B2/example-9
- source: US8820946B2
- example: Example 9, in text.md
- type: projection lens
- elements: 17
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
optical system and projection display apparatus". 15 lenses make a real image of the display. A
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

- Object at a distance of 0.0692 from surface 1.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d15 | d17 | d24 | d31 |
|---|---|---|---|---|
| 1 | 0.6957 | 17.6339 | 6.4894 | -490 |
| 2 | 0.5298 | 18.0841 | 6.2052 | -573 |
| 3 | 0.2545 | 18.8331 | 5.7314 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5 | air |  |
| 3 | sphere | 41.8011 | 8.1546 | 1.8467 / 23.78 |  |
| 4 | sphere | -315.6304 | 0.1991 | air |  |
| 5 | even asphere | 98.9532 | 3.499 | 1.491 / 57.58 |  |
| 6 | even asphere | 165.6896 | 0.1991 | air |  |
| 7 | sphere | 49.4702 | 5.6216 | 1.5891 / 61.14 |  |
| 8 | sphere | 248.8886 | 0.1991 | air |  |
| 9 | sphere | 171.5341 | 1.4992 | 1.5317 / 48.84 |  |
| 10 | sphere | 14.4547 | 13.6544 | 1.497 / 81.54 |  |
| 11 | sphere | -35.5196 | 0.2007 | air |  |
| 12 | sphere | -39.9945 | 4.9397 | 1.6204 / 60.29 |  |
| 13 | sphere | -16.8467 | 1.1991 | 1.8052 / 25.42 |  |
| 14 | sphere | 55.4297 | 6.88 | air |  |
| 15 | sphere | infinity | d15 | air | stop |
| 16 | sphere | 46.7123 | 5.0173 | 1.6204 / 60.29 |  |
| 17 | sphere | -40.7118 | d17 | air |  |
| 18 | sphere | 38.4443 | 7.9447 | 1.6034 / 38.03 |  |
| 19 | sphere | -36.7916 | 1.61 | 1.6031 / 60.64 |  |
| 20 | sphere | 37.9509 | 9.2824 | air |  |
| 21 | sphere | -16.702 | 1.599 | 1.5638 / 60.67 |  |
| 22 | sphere | 452.206 | 3.1068 | air |  |
| 23 | sphere | -64.9384 | 9.5567 | 1.8052 / 25.42 |  |
| 24 | sphere | -24.6111 | d24 | air |  |
| 25 | even asphere | -26.8179 | 5.4991 | 1.491 / 57.58 |  |
| 26 | even asphere | -13.0403 | 1.999 | air |  |
| 27 | sphere | -30.7858 | 2.1992 | 1.8467 / 23.78 |  |
| 28 | sphere | -39.0709 | 6.1758 | air |  |
| 29 | even asphere | -15.3056 | 5.9993 | 1.491 / 57.58 |  |
| 30 | even asphere | -501.1831 | 64.999 | air |  |
| 31 | even asphere | 104.1 | d31 | mirror |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -78.2301 | 9.28004E-05 | 1.31923E-05 | 3.03335E-07 | -1.89404E-09 | -4.46914E-10 | -2.0241E-11 | -4.86548E-13 | -4.31122E-15 | -5.47935E-16 | -1.27378E-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 72.0539 | 7.645E-05 | 1.34748E-05 | 5.15957E-07 | 2.01181E-09 | -4.45172E-10 | -2.38661E-11 | -4.40663E-13 | -3.84598E-14 | -3.42065E-15 | -3.05438E-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | 0.46394 | -7.0019E-05 | -4.04585E-05 | 1.78573E-06 | -5.40981E-09 | -2.53777E-09 | -2.83959E-11 | 4.37761E-12 | 2.3627E-13 | 1.96989E-15 | -6.7585E-16 | -3.56846E-19 | 1.19497E-19 | 8.74422E-21 | 7.22029E-22 | 4.51683E-23 | 2.00233E-25 | 2.04477E-26 | -3.48114E-27 |
| 26 | -0.774624 | -2.09402E-04 | 5.10111E-05 | -1.19251E-06 | -1.27076E-08 | 9.33609E-10 | 3.30128E-11 | 8.10616E-13 | 2.30322E-14 | 1.13996E-15 | 6.02029E-17 | -2.4647E-19 | -3.54127E-20 | -2.08793E-21 | -9.92858E-23 | -3.55919E-24 | -9.29696E-26 | -1.89605E-28 | 2.41636E-28 |
| 29 | -3.21573 | -3.32639E-04 | -1.11117E-05 | 5.24569E-07 | 9.54484E-09 | -4.37713E-12 | -3.5348E-12 | -8.40914E-14 | -1.31855E-15 | 1.24314E-18 | 9.69808E-20 | -2.21451E-20 | -4.03537E-22 | 1.0093E-24 | 5.84037E-25 | 3.26046E-26 | 1.15759E-27 | 1.50936E-29 | -1.78803E-30 |
| 30 | -2.40771e+34 | -2.36245E-04 | -3.26424E-05 | 1.42482E-06 | -1.56859E-08 | -2.56974E-10 | 1.35081E-13 | 8.4467E-14 | 1.64533E-15 | 3.62616E-18 | 3.32418E-19 | -8.84882E-22 | -2.37858E-22 | -1.13504E-23 | -3.13589E-25 | -7.34658E-27 | -7.12509E-29 | 2.57253E-30 | 2.50172E-31 |
| 31 | -0.208728 | -1.39863E-05 | -1.56684E-07 | 1.30334E-09 | -3.36705E-11 | -4.06818E-13 | 3.11657E-15 | 1.2748E-16 | 2.95982E-19 | -3.05769E-20 | 1.66549E-22 | 5.59074E-26 | 5.06086E-28 | 3.12644E-30 | 2.24648E-33 | -2.58918E-34 | -4.11168E-36 | -3.05249E-38 | 1.2387E-40 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 75 | printed | Table 9A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 9A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 230 | printed | Table 9A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tolerance of the image distance is what a shift of the display by 0.01 mm makes. The picture
  is enlarged about 80 to 130 times, so the paraxial image moves by up to 2.3e+02 mm.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- US8967812B2 prints the same lens for one distance of the screen.
- The patent does not print where the display lies. Its distance was calculated from the paraxial
  image on the screen at the middle distance, and it fits the other distances too.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

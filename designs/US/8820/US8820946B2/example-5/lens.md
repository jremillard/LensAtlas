# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-5
- source: US8820946B2
- example: Example 5, in text.md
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
| 1 | 2.41056 | 0.528322 | 11.2859 | -490 |
| 2 | 2.51578 | 0.516886 | 11.1921 | -573 |
| 3 | 2.69575 | 0.495855 | 11.0332 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5595 | air |  |
| 3 | even asphere | 52.6579 | 3.581 | 1.491 / 57.58 |  |
| 4 | even asphere | 152.6449 | 0.3991 | air |  |
| 5 | sphere | 44.4852 | 9.8412 | 1.8052 / 25.42 |  |
| 6 | sphere | -83.4159 | 9.1149 | air |  |
| 7 | sphere | 66.5065 | 1.449 | 1.699 / 30.13 |  |
| 8 | sphere | 15.7948 | 13.0336 | 1.497 / 81.54 |  |
| 9 | sphere | -31.2978 | 0.1991 | air |  |
| 10 | sphere | -36.8845 | 6.7959 | 1.6516 / 58.55 |  |
| 11 | sphere | -16.8569 | 1.209 | 1.8052 / 25.42 |  |
| 12 | sphere | 248.3517 | 2.07 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 41.8352 | 5.3561 | 1.6935 / 53.21 |  |
| 15 | sphere | -33.1071 | d15 | air |  |
| 16 | sphere | 28.9497 | 7.1785 | 1.5814 / 40.75 |  |
| 17 | sphere | -21.3754 | 1.199 | 1.804 / 46.57 |  |
| 18 | sphere | 19.6341 | d18 | air |  |
| 19 | sphere | -15.4877 | 1.6871 | 1.4875 / 70.23 |  |
| 20 | sphere | -671.8167 | 2.9162 | air |  |
| 21 | sphere | -56.1709 | 9.7093 | 1.8052 / 25.42 |  |
| 22 | sphere | -22.8972 | 15.3018 | air |  |
| 23 | even asphere | -14.2645 | 6.0911 | 1.491 / 57.58 |  |
| 24 | even asphere | -11.614 | 13.5425 | air |  |
| 25 | even asphere | -18.6795 | 5.9991 | 1.491 / 57.58 |  |
| 26 | even asphere | -342.4126 | 70.1713 | air |  |
| 27 | even asphere | 100.2827 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -10.56808 | 3.90948E-05 | 1.25005E-06 | 6.20555E-08 | 1.69303E-08 | 9.4276E-11 | -1.35851E-11 | -2.11578E-13 | 1.57525E-14 | 1.58103E-15 | -6.44119E-17 | -3.26717E-18 | -1.45701E-19 | -5.11427E-21 | 4.96215E-22 | 0 | 0 | 0 | 0 |
| 4 | 46.6282 | 7.06165E-06 | 6.14432E-06 | 8.6202E-08 | 4.393E-09 | 3.82268E-10 | 2.50732E-11 | 7.94808E-13 | -9.60959E-14 | -3.33408E-15 | 1.47626E-16 | -4.17513E-18 | -4.7559E-20 | 6.94274E-21 | -1.92333E-22 | 0 | 0 | 0 | 0 |
| 23 | -0.733081 | -1.53333E-04 | 1.25241E-05 | 1.44796E-06 | -1.59695E-08 | -2.03102E-09 | -3.62392E-11 | 4.36474E-12 | 2.00642E-13 | 1.0038E-15 | -7.27707E-16 | 3.60076E-18 | 2.68523E-19 | 4.97273E-21 | 1.24159E-23 | 3.96067E-23 | -1.58537E-24 | -3.15539E-26 | 1.41141E-27 |
| 24 | -0.856126 | -2.90437E-04 | 5.81555E-05 | -8.6065E-07 | -8.15486E-09 | 9.79408E-10 | 1.87929E-11 | -6.82753E-14 | -1.41864E-14 | -1.75609E-16 | 2.38843E-17 | -7.5098E-19 | -2.16079E-20 | -2.06221E-22 | -3.51584E-24 | 6.69076E-25 | 2.94471E-26 | -3.1414E-29 | -3.65346E-29 |
| 25 | -4.94057 | -9.63204E-04 | -1.84799E-05 | 3.81619E-07 | 9.58265E-09 | 1.47866E-10 | 3.69046E-12 | 1.25216E-13 | 3.55253E-15 | 1.06704E-16 | 8.14116E-19 | -4.48315E-20 | -3.5708E-21 | -1.4848E-22 | -5.33388E-24 | -1.32826E-25 | -2.94367E-27 | 2.4869E-29 | 6.41362E-30 |
| 26 | -2.11564e+19 | -7.2666E-04 | -2.68005E-05 | 1.69085E-06 | -2.15638E-08 | -4.59506E-10 | 1.20724E-12 | 2.39249E-13 | 6.17326E-15 | 2.43755E-17 | -1.55639E-18 | -7.7565E-20 | -2.41892E-21 | -3.66469E-23 | 2.50164E-25 | 3.91468E-26 | 1.2885E-27 | 2.14227E-29 | -1.05354E-30 |
| 27 | -0.253173 | -2.38685E-05 | -1.5824E-07 | 5.85827E-08 | -2.39438E-09 | 1.80843E-11 | 7.77866E-13 | -1.83677E-14 | 1.03032E-16 | 1.83965E-19 | 1.38245E-20 | -2.34466E-22 | -5.22623E-25 | 4.19015E-27 | 4.01783E-28 | -3.05E-30 | -2.49743E-32 | 3.50844E-34 | -1.06822E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 5A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 5A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 5A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tolerance of the image distance is what a shift of the display by 0.01 mm makes. The picture
  is enlarged about 80 to 130 times, so the paraxial image moves by up to 2.2e+02 mm.
- Misprint corrected: the two aspheric surfaces of the first plastic lens are printed as 5 and 6.
  They are surfaces 3 and 4, those of the thin lens of index 1.491, as the asphere of the other
  examples. Only then is the picture sharp.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- US8967812B2 prints the same lens for one distance of the screen.
- The patent does not print where the display lies. It was put at surface 1, the front of the glass
  block: there the paraxial image falls on the screen at every printed distance.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

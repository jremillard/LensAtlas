# Projection system with a curved mirror, 12 lenses

- lens: US8820946B2/example-7
- source: US8820946B2
- example: Example 7, in text.md
- type: projection lens
- elements: 14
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
optical system and projection display apparatus". 12 lenses make a real image of the display. A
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
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d10 | d12 | d15 | d24 |
|---|---|---|---|---|
| 1 | 2.24229 | 1.33223 | 11.1372 | -490 |
| 2 | 2.31 | 1.32 | 11.07 | -573 |
| 3 | 2.43677 | 1.31064 | 10.9643 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5599 | air |  |
| 3 | sphere | 40.7742 | 8.6108 | 1.8467 / 23.78 |  |
| 4 | sphere | -277.0101 | 0.4003 | air |  |
| 5 | even asphere | 28.3787 | 9.0977 | 1.491 / 57.58 |  |
| 6 | even asphere | -539.2913 | 5.3516 | air |  |
| 7 | sphere | -92.5178 | 1.4491 | 1.699 / 30.13 |  |
| 8 | sphere | 13.1029 | 20.0209 | 1.497 / 81.54 |  |
| 9 | sphere | -15.0323 | 3.001 | 1.7552 / 27.51 |  |
| 10 | sphere | -43.7605 | d10 | air |  |
| 11 | sphere | 80.6508 | 5.6893 | 1.6779 / 55.34 |  |
| 12 | sphere | -27.699 | d12 | air |  |
| 13 | sphere | 40.5991 | 9.4136 | 1.5174 / 52.43 |  |
| 14 | sphere | -18.8096 | 1.1991 | 1.7292 / 54.68 |  |
| 15 | sphere | 23.0212 | d15 | air |  |
| 16 | sphere | -18.0561 | 1.5491 | 1.5638 / 60.67 |  |
| 17 | sphere | -225.0269 | 2.5208 | air |  |
| 18 | sphere | -54.4607 | 10.0605 | 1.8467 / 23.78 |  |
| 19 | sphere | -23.8224 | 14.2462 | air |  |
| 20 | even asphere | -13.743 | 6.2062 | 1.491 / 57.58 |  |
| 21 | even asphere | -11.4787 | 13.7577 | air |  |
| 22 | even asphere | -18.4986 | 5.999 | 1.491 / 57.58 |  |
| 23 | even asphere | -330.6966 | 67.7378 | air |  |
| 24 | even asphere | 101.6137 | d24 | mirror |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -1.779413 | 2.31397E-05 | 2.27349E-06 | 2.66966E-07 | 1.55985E-09 | -5.46519E-10 | -1.64336E-11 | 4.13038E-13 | 2.91155E-14 | 5.34137E-16 | -1.64473E-16 | -6.19201E-18 | -1.14442E-19 | -6.52551E-21 | -1.80175E-21 | 0 | 0 | 0 | 0 |
| 6 | -5184.2 | -1.46476E-05 | 9.89808E-06 | -7.99591E-08 | -2.75954E-09 | -2.18569E-10 | -4.95932E-12 | -3.10845E-13 | -1.33305E-13 | -4.25229E-15 | -1.163E-17 | -1.57642E-17 | -6.26731E-19 | 2.38661E-21 | 3.59684E-21 | 0 | 0 | 0 | 0 |
| 20 | -0.723249 | -5.9479E-05 | 9.175E-06 | 1.46278E-06 | -1.75872E-08 | -1.96068E-09 | -3.01968E-11 | 4.58766E-12 | 2.05953E-13 | 1.19731E-15 | -7.44207E-16 | 3.22841E-18 | 2.74021E-19 | 4.44416E-21 | 2.85901E-24 | 4.33966E-23 | -1.54781E-24 | -3.04687E-26 | 1.39342E-27 |
| 21 | -0.857104 | -2.30798E-04 | 5.65733E-05 | -1.00689E-06 | -9.20252E-09 | 9.94458E-10 | 1.99825E-11 | -5.1563E-15 | -1.25381E-14 | -1.11446E-16 | 2.75303E-17 | -7.26796E-19 | -2.02766E-20 | -6.45205E-23 | -5.99576E-24 | 7.33482E-25 | 2.49076E-26 | 6.08107E-29 | -3.45919E-29 |
| 22 | -4.75815 | -9.83063E-04 | -2.09098E-05 | 2.9998E-07 | 8.38673E-09 | 1.64644E-10 | 5.25237E-12 | 1.72678E-13 | 5.14792E-15 | 1.40476E-16 | 1.74628E-18 | -3.52188E-20 | -3.45601E-21 | -1.62113E-22 | -5.82212E-24 | -1.33462E-25 | -3.71857E-27 | 1.67066E-29 | 5.43529E-30 |
| 23 | -2.11606e+19 | -7.74939E-04 | -2.57962E-05 | 1.68E-06 | -2.25859E-08 | -4.74089E-10 | 1.63767E-12 | 2.59523E-13 | 6.54583E-15 | 2.56032E-17 | -1.70713E-18 | -8.45853E-20 | -2.58075E-21 | -3.70298E-23 | 2.32836E-25 | 4.21565E-26 | 1.32232E-27 | 2.13272E-29 | -1.07394E-30 |
| 24 | -0.264552 | -2.2118E-05 | -1.81546E-07 | 5.87594E-08 | -2.3924E-09 | 1.80719E-11 | 7.77762E-13 | -1.83676E-14 | 1.03032E-16 | 1.84024E-19 | 1.3825E-20 | -2.34462E-22 | -5.22612E-25 | 4.19003E-27 | 4.01781E-28 | -3.05003E-30 | -2.49745E-32 | 3.50846E-34 | -1.06818E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 7A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 110 | printed | Table 7A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 7A |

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

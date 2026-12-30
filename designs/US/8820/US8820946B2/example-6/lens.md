# Projection system with a curved mirror, 12 lenses

- lens: US8820946B2/example-6
- source: US8820946B2
- example: Example 6, in text.md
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
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text. The display lies between about 2 and 12 mm from the axis, judged by
  the ray paths.
- Image: the screen, at the last thickness behind the mirror.

| position | d10 | d12 | d15 | d24 |
|---|---|---|---|---|
| 1 | 1.41544 | 3.86794 | 11.072 | -490 |
| 2 | 1.5 | 3.86 | 11 | -573 |
| 3 | 1.63564 | 3.85063 | 10.8691 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5608 | air |  |
| 3 | even asphere | 38.4967 | 4.569 | 1.491 / 57.58 |  |
| 4 | even asphere | 158.64 | 0.9241 | air |  |
| 5 | sphere | 56.3931 | 8.5532 | 1.8467 / 23.78 |  |
| 6 | sphere | -92.7543 | 11.6533 | air |  |
| 7 | sphere | 116.3774 | 1.4491 | 1.699 / 30.13 |  |
| 8 | sphere | 14.5867 | 20.0193 | 1.497 / 81.54 |  |
| 9 | sphere | -19.8118 | 3.0009 | 1.8467 / 23.78 |  |
| 10 | sphere | -60.8004 | d10 | air |  |
| 11 | sphere | 57.9425 | 5.5041 | 1.6516 / 58.55 |  |
| 12 | sphere | -31.1542 | d12 | air |  |
| 13 | sphere | 49.9186 | 8.6529 | 1.5174 / 52.43 |  |
| 14 | sphere | -18.9797 | 1.1991 | 1.7292 / 54.68 |  |
| 15 | sphere | 23.1321 | d15 | air |  |
| 16 | sphere | -16.2427 | 1.549 | 1.5163 / 64.14 |  |
| 17 | sphere | -155.0553 | 2.8971 | air |  |
| 18 | sphere | -48.9817 | 10.3669 | 1.8467 / 23.78 |  |
| 19 | sphere | -23.3418 | 13.879 | air |  |
| 20 | even asphere | -15.9596 | 5.9991 | 1.491 / 57.58 |  |
| 21 | even asphere | -12.3006 | 13.098 | air |  |
| 22 | even asphere | -18.3249 | 6.001 | 1.491 / 57.58 |  |
| 23 | even asphere | -341.983 | 65.3437 | air |  |
| 24 | even asphere | 98.7574 | d24 | mirror |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -3.62839 | 1.77611E-05 | 1.78884E-06 | 7.40868E-08 | 1.21841E-08 | -1.18847E-10 | -2.05767E-11 | -2.77853E-13 | 2.17709E-14 | 2.22542E-15 | -2.26347E-17 | -1.40675E-18 | -8.00125E-20 | -5.76402E-21 | 1.99536E-22 | 0 | 0 | 0 | 0 |
| 4 | 49.7723 | -8.99366E-06 | 7.9876E-06 | 1.13829E-08 | -5.72237E-10 | 1.2504E-10 | 1.38754E-11 | 5.63368E-13 | -8.9452E-14 | -2.21825E-15 | 2.09197E-16 | -1.7414E-18 | 4.61192E-21 | 4.57192E-21 | -4.8973E-22 | 0 | 0 | 0 | 0 |
| 20 | -0.719747 | -9.48437E-05 | 1.69929E-06 | 1.46859E-06 | -1.4589E-08 | -2.11261E-09 | -4.03669E-11 | 4.22134E-12 | 1.9808E-13 | 1.09225E-15 | -7.40909E-16 | 3.32354E-18 | 2.77477E-19 | 4.14825E-21 | -1.4875E-23 | 4.19762E-23 | -1.60418E-24 | -3.25077E-26 | 1.34518E-27 |
| 21 | -0.857636 | -2.72545E-04 | 5.4845E-05 | -9.75906E-07 | -9.7269E-09 | 9.73849E-10 | 1.99617E-11 | -2.77845E-15 | -1.26211E-14 | -1.31012E-16 | 2.60641E-17 | -7.88331E-19 | -2.31007E-20 | -1.21831E-22 | -9.06151E-24 | 6.51832E-25 | 2.43227E-26 | 1.28714E-28 | -2.66733E-29 |
| 22 | -4.50292 | -9.88956E-04 | -1.84504E-05 | 3.51414E-07 | 8.70143E-09 | 1.44785E-10 | 4.41458E-12 | 1.49656E-13 | 4.57177E-15 | 1.29454E-16 | 1.61652E-18 | -3.36853E-20 | -3.12858E-21 | -1.49102E-22 | -5.33971E-24 | -1.21704E-25 | -3.46836E-27 | 1.0154E-29 | 4.74815E-30 |
| 23 | -2.11604e+19 | -7.4532E-04 | -2.6858E-05 | 1.72187E-06 | -2.29617E-08 | -4.58313E-10 | 8.68166E-13 | 2.48711E-13 | 6.35878E-15 | 2.36782E-17 | -1.69279E-18 | -8.39253E-20 | -2.53971E-21 | -3.66456E-23 | 2.30476E-25 | 4.11513E-26 | 1.27225E-27 | 1.92009E-29 | -1.17069E-30 |
| 24 | -0.25921 | -2.33569E-05 | -1.88736E-07 | 5.86642E-08 | -2.39278E-09 | 1.80773E-11 | 7.77816E-13 | -1.83678E-14 | 1.03031E-16 | 1.8397E-19 | 1.38246E-20 | -2.34465E-22 | -5.22617E-25 | 4.19016E-27 | 4.01783E-28 | -3.05001E-30 | -2.49743E-32 | 3.50843E-34 | -1.06822E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 6A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 6A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 6A |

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

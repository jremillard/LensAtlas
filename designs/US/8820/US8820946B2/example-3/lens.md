# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-3
- source: US8820946B2
- example: Example 3, in text.md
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
| 1 | 8.7676 | 3.8211 | 11.0395 | -490 |
| 2 | 9.0293 | 3.7936 | 10.8054 | -573 |
| 3 | 9.4715 | 3.7452 | 10.4115 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5545 | air |  |
| 3 | sphere | 47.3915 | 9.1132 | 1.8467 / 23.78 |  |
| 4 | sphere | -95.8752 | 0.5093 | air |  |
| 5 | even asphere | 1261.6982 | 3.9532 | 1.491 / 57.58 |  |
| 6 | even asphere | 132.1767 | 0.3998 | air |  |
| 7 | sphere | 34.5179 | 1.4491 | 1.6889 / 31.07 |  |
| 8 | sphere | 18.2033 | 15.4141 | 1.497 / 81.54 |  |
| 9 | sphere | -38.7607 | 0.1991 | air |  |
| 10 | sphere | -99.6791 | 6.9616 | 1.6968 / 55.53 |  |
| 11 | sphere | -23.7129 | 1.1991 | 1.8467 / 23.78 |  |
| 12 | sphere | 56.2554 | 8.87 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 51.268 | 6.1446 | 1.713 / 53.87 |  |
| 15 | sphere | -46.4335 | d15 | air |  |
| 16 | sphere | 38.9667 | 10.4404 | 1.5814 / 40.75 |  |
| 17 | sphere | -24.0084 | 2.5079 | 1.8348 / 42.71 |  |
| 18 | sphere | 28.9282 | d18 | air |  |
| 19 | sphere | -26.3492 | 1.5491 | 1.6516 / 58.55 |  |
| 20 | sphere | -187.9535 | 0.5448 | air |  |
| 21 | sphere | -120.8037 | 7.2796 | 1.8467 / 23.78 |  |
| 22 | sphere | -30.7965 | 12.5899 | air |  |
| 23 | even asphere | -12.2997 | 6.4616 | 1.491 / 57.58 |  |
| 24 | even asphere | -11.5851 | 15.7858 | air |  |
| 25 | even asphere | -18.0867 | 5.9994 | 1.491 / 57.58 |  |
| 26 | even asphere | -383.0006 | 53.001 | air |  |
| 27 | even asphere | 108.6321 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -191528 | 8.51333E-05 | -3.09124E-06 | 1.18847E-07 | 1.15797E-08 | -4.305E-10 | -4.21111E-11 | -1.3616E-12 | -2.89907E-15 | 2.30887E-15 | 4.69213E-17 | 3.58382E-18 | 6.02563E-20 | -2.72639E-21 | -3.53207E-22 | 0 | 0 | 0 | 0 |
| 6 | 34.1731 | 3.35077E-05 | 1.01727E-05 | 1.92291E-07 | 3.41993E-09 | -2.01323E-10 | -1.89262E-11 | -1.12284E-12 | -1.56911E-13 | -2.81306E-15 | 3.02434E-16 | 7.74963E-18 | 4.99275E-19 | 1.24487E-20 | -2.48936E-21 | 0 | 0 | 0 | 0 |
| 23 | -0.792108 | -2.18512E-04 | 2.05199E-05 | 1.82517E-06 | -2.61242E-08 | -2.60321E-09 | -4.03365E-11 | 4.96907E-12 | 2.38143E-13 | 2.22161E-15 | -7.25327E-16 | 3.00651E-18 | 1.45206E-19 | -9.70622E-22 | -2.55161E-22 | 2.68879E-23 | -1.58884E-24 | -4.19285E-27 | 3.9561E-27 |
| 24 | -0.849859 | -3.01729E-04 | 5.85251E-05 | -7.2482E-07 | -1.20775E-09 | 9.99964E-10 | 1.69961E-11 | -2.13168E-13 | -2.29076E-14 | -4.39048E-16 | 1.5172E-17 | -9.77451E-19 | -2.51941E-20 | -3.0138E-22 | 2.27477E-24 | 1.04507E-24 | 4.7281E-26 | 1.36337E-27 | 3.42773E-29 |
| 25 | -4.38 | -9.76793E-04 | -1.94797E-05 | 1.01355E-07 | -3.65208E-09 | -2.23763E-10 | -3.20825E-12 | 1.56982E-13 | 1.09956E-14 | 5.38131E-16 | 1.91984E-17 | 5.09907E-19 | 9.77583E-21 | -9.66262E-23 | -2.38915E-23 | -1.50468E-24 | -9.06632E-26 | -4.26075E-27 | -1.94652E-28 |
| 26 | -2.11564e+19 | -7.29692E-04 | -2.69126E-05 | 1.60547E-06 | -2.45364E-08 | -4.80158E-10 | 6.45159E-13 | 2.61076E-13 | 7.42843E-15 | 2.79067E-18 | -2.17897E-18 | -1.26037E-19 | -2.05555E-21 | -1.02277E-23 | 1.93401E-24 | 7.61656E-26 | 1.78437E-27 | -3.18516E-29 | -4.87944E-30 |
| 27 | -0.284284 | -1.93331E-05 | -1.61655E-07 | 5.84202E-08 | -2.39382E-09 | 1.80996E-11 | 7.78011E-13 | -1.83665E-14 | 1.03035E-16 | 1.83954E-19 | 1.3824E-20 | -2.34472E-22 | -5.22665E-25 | 4.19007E-27 | 4.01787E-28 | -3.04993E-30 | -2.49735E-32 | 3.50848E-34 | -1.06829E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 3A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 3A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 3A |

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

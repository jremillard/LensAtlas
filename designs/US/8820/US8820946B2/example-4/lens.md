# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-4
- source: US8820946B2
- example: Example 4, in text.md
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
| 1 | 6.3281 | 0.6053 | 10.7781 | -490 |
| 2 | 6.5216 | 0.5654 | 10.6244 | -573 |
| 3 | 6.8308 | 0.4977 | 10.3829 | -818.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5785 | air |  |
| 3 | sphere | 39.8093 | 9.6007 | 1.8467 / 23.78 |  |
| 4 | sphere | -129.9773 | 0.1998 | air |  |
| 5 | even asphere | 359.3582 | 3.4135 | 1.491 / 57.58 |  |
| 6 | even asphere | 135.1747 | 0.1991 | air |  |
| 7 | sphere | 25.9518 | 1.9075 | 1.74 / 28.30 |  |
| 8 | sphere | 17.5154 | 13.9539 | 1.497 / 81.54 |  |
| 9 | sphere | -39.2692 | 0.199 | air |  |
| 10 | sphere | -66.4654 | 7.4407 | 1.6779 / 55.34 |  |
| 11 | sphere | -15.6767 | 1.1991 | 1.8467 / 23.78 |  |
| 12 | sphere | 38.0214 | 4.94 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 58.4974 | 5.8193 | 1.7205 / 34.71 |  |
| 15 | sphere | -29.8304 | d15 | air |  |
| 16 | sphere | 34.0192 | 8.9406 | 1.5955 / 39.24 |  |
| 17 | sphere | -19.5683 | 1.1991 | 1.8 / 29.84 |  |
| 18 | sphere | 28.0561 | d18 | air |  |
| 19 | sphere | -20.546 | 1.4991 | 1.6228 / 57.05 |  |
| 20 | sphere | 17428.2435 | 1.5654 | air |  |
| 21 | sphere | -100.0262 | 9.9608 | 1.8467 / 23.78 |  |
| 22 | sphere | -23.734 | 7.2801 | air |  |
| 23 | even asphere | -12.1728 | 9.4285 | 1.491 / 57.58 |  |
| 24 | even asphere | -11.3306 | 9.8323 | air |  |
| 25 | even asphere | -16.7083 | 6.7022 | 1.491 / 57.58 |  |
| 26 | even asphere | -326.7186 | 78.1271 | air |  |
| 27 | even asphere | 103.4501 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -12515.6 | 1.575E-04 | -2.72972E-06 | 2.43007E-07 | 1.76324E-08 | -4.19159E-10 | -5.65819E-11 | -2.28301E-12 | -3.61938E-14 | 1.87597E-15 | 7.83954E-17 | 6.59213E-18 | 2.53559E-19 | -2.96218E-21 | -1.01016E-21 | 0 | 0 | 0 | 0 |
| 6 | 53.2225 | 1.33981E-05 | 1.48431E-05 | 3.91515E-07 | 7.08162E-09 | -3.37182E-10 | -3.45886E-11 | -2.11274E-12 | -1.8535E-13 | -3.67777E-15 | 3.2344E-16 | 8.67859E-18 | 4.24231E-19 | -5.95982E-21 | -3.94874E-21 | 0 | 0 | 0 | 0 |
| 23 | -0.731704 | -1.23356E-04 | 1.46532E-05 | 1.93289E-06 | -1.27629E-08 | -2.37989E-09 | -5.04841E-11 | 4.20205E-12 | 2.15067E-13 | 1.88775E-15 | -7.13399E-16 | 4.49096E-18 | 2.21599E-19 | 2.98857E-21 | -4.99777E-23 | 3.76775E-23 | -1.04328E-24 | 1.85163E-26 | 4.85241E-27 |
| 24 | -0.849893 | -1.98635E-04 | 6.73802E-05 | -7.62731E-07 | -6.56215E-09 | 8.70989E-10 | 1.65041E-11 | -1.08637E-13 | -1.62143E-14 | -1.20999E-16 | 2.82086E-17 | -5.12574E-19 | -9.84277E-21 | 1.32805E-22 | 9.99786E-24 | 9.72903E-25 | 2.92946E-26 | -1.85087E-28 | -5.31386E-29 |
| 25 | -3.98459 | -7.84881E-04 | -1.22326E-05 | 5.08375E-07 | 1.11203E-08 | 1.37073E-10 | 2.02383E-12 | 6.45811E-14 | 1.43029E-15 | 6.18624E-17 | -2.11004E-19 | -4.41489E-20 | -2.94747E-21 | -1.01203E-22 | -3.51684E-24 | -8.82866E-26 | -1.22019E-27 | 3.67208E-29 | 5.5683E-30 |
| 26 | -2.11564e+19 | -6.15017E-04 | -2.59019E-05 | 1.75194E-06 | -2.18107E-08 | -4.51687E-10 | 5.39371E-13 | 2.34711E-13 | 5.67884E-15 | 2.27233E-17 | -1.72776E-18 | -8.91949E-20 | -2.23932E-21 | -2.74009E-23 | 5.79336E-25 | 4.76265E-26 | 1.46634E-27 | 1.82551E-29 | -1.27619E-30 |
| 27 | -0.271262 | -2.79075E-05 | -8.838E-08 | 5.89582E-08 | -2.39716E-09 | 1.80556E-11 | 7.77753E-13 | -1.83674E-14 | 1.03049E-16 | 1.84118E-19 | 1.38256E-20 | -2.34461E-22 | -5.22642E-25 | 4.18946E-27 | 4.01774E-28 | -3.05009E-30 | -2.49745E-32 | 3.50848E-34 | -1.06811E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 77 | printed | Table 4A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 4A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -818.5 | mm | 220 | printed | Table 4A |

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

# Projection system with a curved mirror, 13 lenses

- lens: US8820946B2/example-2
- source: US8820946B2
- example: Example 2, in text.md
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
| 1 | 7.8495 | 3.6932 | 10.9931 | -490 |
| 2 | 7.985 | 3.6684 | 10.8824 | -573 |
| 3 | 8.1199 | 3.64 | 10.7759 | -712 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32 | 1.5163 / 64.14 | plane plate |
| 2 | sphere | infinity | 13.5649 | air |  |
| 3 | sphere | 38.9322 | 9.9291 | 1.8052 / 25.42 |  |
| 4 | sphere | -100.8997 | 0.3009 | air |  |
| 5 | even asphere | 160.3467 | 3.5 | 1.491 / 57.58 |  |
| 6 | even asphere | 144.133 | 0.5832 | air |  |
| 7 | sphere | 38.0917 | 1.4507 | 1.6398 / 34.46 |  |
| 8 | sphere | 17.8153 | 13.5111 | 1.497 / 81.54 |  |
| 9 | sphere | -38.7799 | 0.201 | air |  |
| 10 | sphere | -120.6792 | 7.8123 | 1.6516 / 58.55 |  |
| 11 | sphere | -17.3849 | 1.1994 | 1.8052 / 25.42 |  |
| 12 | sphere | 37.4174 | 5.88 | air |  |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | 67.9099 | 5.3851 | 1.7725 / 49.60 |  |
| 15 | sphere | -35.2544 | d15 | air |  |
| 16 | sphere | 39.5852 | 8.699 | 1.5481 / 45.79 |  |
| 17 | sphere | -21.5727 | 1.2508 | 1.7859 / 44.20 |  |
| 18 | sphere | 29.592 | d18 | air |  |
| 19 | sphere | -23.2275 | 1.5491 | 1.5163 / 64.14 |  |
| 20 | sphere | 987.5693 | 2.648 | air |  |
| 21 | sphere | -75.5954 | 10.0741 | 1.8052 / 25.42 |  |
| 22 | sphere | -26.1429 | 9.0981 | air |  |
| 23 | even asphere | -13.1472 | 6.6337 | 1.491 / 57.58 |  |
| 24 | even asphere | -11.5707 | 12.384 | air |  |
| 25 | even asphere | -17.0201 | 6.0007 | 1.491 / 57.58 |  |
| 26 | even asphere | -262.2886 | 65.4871 | air |  |
| 27 | even asphere | 107.7456 | d27 | mirror |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | -164.447 | -2.60759E-06 | -3.90895E-06 | -4.14765E-08 | 7.38772E-09 | -3.9534E-10 | -3.42856E-11 | -9.13313E-13 | 1.14953E-14 | 2.25548E-15 | -1.26798E-17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 51.3729 | -2.28856E-05 | 6.33805E-06 | 9.66429E-08 | -1.63572E-09 | -1.4426E-10 | -3.05997E-12 | -5.91716E-13 | -1.40242E-13 | -3.84E-15 | 2.26304E-16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | -0.764343 | -5.10713E-05 | 1.21696E-05 | 1.98897E-06 | -2.34554E-08 | -2.37789E-09 | -4.4413E-11 | 4.30845E-12 | 2.0654E-13 | 1.23045E-15 | -7.41194E-16 | 3.74461E-18 | 2.20442E-19 | 3.31888E-21 | -8.60615E-23 | 3.24686E-23 | -1.58602E-24 | -1.97036E-26 | 2.67664E-27 |
| 24 | -0.838956 | -2.42398E-04 | 6.6324E-05 | -7.38265E-07 | -6.74886E-09 | 8.2608E-10 | 1.37758E-11 | -2.24084E-13 | -2.01022E-14 | -2.34019E-16 | 2.55361E-17 | -5.24841E-19 | -7.53376E-21 | 2.94632E-22 | 2.03503E-23 | 1.39249E-24 | 4.12223E-26 | 1.64913E-28 | -5.90507E-29 |
| 25 | -3.84753 | -9.01939E-04 | -1.96038E-05 | 3.7384E-07 | 9.62218E-09 | 1.46123E-10 | 3.57107E-12 | 1.39519E-13 | 4.25173E-15 | 1.54365E-16 | 2.54651E-18 | 3.03296E-20 | -1.26304E-21 | -7.24686E-23 | -3.5703E-24 | -1.22366E-25 | -3.10603E-27 | -4.59577E-29 | 2.7715E-30 |
| 26 | -2.11564e+19 | -7.62578E-04 | -2.25102E-05 | 1.64204E-06 | -2.26224E-08 | -4.36597E-10 | 1.21646E-12 | 2.51165E-13 | 6.09158E-15 | 2.99953E-17 | -1.70719E-18 | -9.42189E-20 | -2.51963E-21 | -3.79307E-23 | 2.84469E-25 | 4.09566E-26 | 1.4018E-27 | 2.15248E-29 | -9.97313E-31 |
| 27 | -0.234268 | -2.24969E-05 | -1.31593E-07 | 5.8617E-08 | -2.39488E-09 | 1.80866E-11 | 7.77894E-13 | -1.83674E-14 | 1.03036E-16 | 1.83997E-19 | 1.38247E-20 | -2.34465E-22 | -5.22619E-25 | 4.19007E-27 | 4.01782E-28 | -3.05002E-30 | -2.49744E-32 | 3.50845E-34 | -1.06816E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| s_1 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 1 | -490 | mm | 76 | printed | Table 2A |
| s_2 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 2 | -573 | mm | 100 | printed | Table 2A |
| s_3 | distance of the paraxial image from the mirror, for the display at the object distance of the System section | position 3 | -712 | mm | 160 | printed | Table 2A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tolerance of the image distance is what a shift of the display by 0.01 mm makes. The picture
  is enlarged about 80 to 130 times, so the paraxial image moves by up to 1.6e+02 mm.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
  Only so is the picture sharp.
- US8967812B2 prints the same lens for one distance of the screen.
- The patent does not print where the display lies. It was put at surface 1, the front of the glass
  block: there the paraxial image falls on the screen at every printed distance.
- Traced with real rays, points of the display up to 11 mm from the axis are sharp on the screen,
  and the picture has almost no distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.

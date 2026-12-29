# Projection television lens fully corrected for color, 6 lenses, f = 138 mm

- lens: US4963007A/table-4
- source: US4963007A
- example: Table IV, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d4 | d8 |
|---|---|---|---|---|
| 1 | 138 | 2023 | 26.25 | 28.88 |
| 2 | 140.4 | 3398 | 29.1 | 22.56 |
| 3 | 142.3 | 6981 | 31.37 | 17.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.9194 | 33.5 | 1.49354 / 57.34 |  |
| 2 | 658.9023 | 3.5151 | air | asphere |
| 3 | -548.1886 | 9 | 1.59495 / 30.7 | asphere |
| 4 | 287.3305 | d4 | air | asphere |
| 5 | 93.2579 | 31 | 1.64128 / 55.19 |  |
| 6 | -267.6059 | 0.2 | air |  |
| 7 | 418.1418 | 8 | 1.59495 / 30.7 | asphere |
| 8 | 93.2263 | d8 | air | asphere |
| 9 | 158.239 | 18 | 1.49354 / 57.34 | asphere |
| 10 | -1011.309 | 40.8304 | air | asphere |
| 11 | -59.1138 | 5 | 1.49354 / 57.34 | asphere |
| 12 | -66.5 | 7 | 1.439 / 55 |  |
| 13 | infinity | 10.3 | 1.537 / 50 |  |
| 14 | infinity | -0.0004 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3232E-07 | 4.2953E-12 | 2.2237E-15 | 2.8556E-18 | -1.0121E-21 | 5.5278E-26 |
| 3 | 0 | 2.9504E-08 | 8.5467E-12 | 5.263E-16 | -5.1414E-19 | -1.1801E-22 | -2.8899E-27 |
| 4 | 0 | 4.3027E-07 | 2.9611E-11 | 2.8426E-15 | -2.7848E-18 | 3.3655E-22 | 2.4211E-26 |
| 7 | 0 | -1.6002E-07 | 9.2877E-11 | -3.6095E-14 | 5.5299E-18 | -4.0886E-22 | -4.9637E-26 |
| 8 | 0 | 1.2375E-07 | 1.7993E-10 | -4.368E-14 | 7.2048E-18 | 3.8525E-21 | -9.0356E-25 |
| 9 | 0 | 2.1084E-07 | -5.0871E-11 | 2.6661E-14 | -8.8729E-18 | 1.0243E-21 | 1.6196E-26 |
| 10 | 0 | 6.6547E-08 | 7.6684E-13 | -3.3818E-14 | 3.4535E-18 | 9.2518E-22 | -3.0429E-25 |
| 11 | 0 | -2.0945E-07 | -1.0691E-10 | 1.6506E-13 | 8.3919E-19 | -2.3434E-20 | 5.7245E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 138 | mm | 0.552 | printed | Table IV in text.md |
| f_2 | focal length, position 2 | 2 | 140.4 | mm | 0.562 | printed | Table IV in text.md |
| f_3 | focal length, position 3 | 3 | 142.3 | mm | 0.569 | printed | Table IV in text.md |
| magnification_1 | magnification, position 1 | 1 | -0.076 |  | 0.000304 | printed | Table VIII in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.044 |  | 0.000176 | printed | Table VIII in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.021 |  | 8.4e-05 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices of the table are for green light (e line, 546 nm), the main color of the picture tube.
- The last printed thickness is almost zero: the picture lies on the inside of the glass plate of
  the tube. The distance of the screen is not printed. It is calculated from the printed
  magnification. The paraxial image then lies a few tenths of a mm behind the plate, and rays
  further out meet on the plate itself.
- The table was read by an AI from the text of the patent and traced before it was taken.

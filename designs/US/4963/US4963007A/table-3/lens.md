# Projection television lens fully corrected for color, 7 lenses, f = 140.2 mm

- lens: US4963007A/table-3
- source: US4963007A
- example: Table III, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.0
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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d10 | d14 |
|---|---|---|---|---|
| 1 | 140.2 | 3757 | 19.81 | 4.16 |
| 2 | 140.9 | 8251 | 17.44 | 3 |
| 3 | 139.4 | 2204 | 22.71 | 5.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.0413 | 19 | 1.49354 / 57.34 | asphere |
| 2 | 279.5864 | 20.102 | air | asphere |
| 3 | -270.8739 | 9 | 1.59495 / 30.7 | asphere |
| 4 | 270.8739 | 14.9593 | air | asphere |
| 5 | 171.0173 | 40.5796 | 1.51872 / 64.02 |  |
| 6 | -171.0173 | 0.2 | air |  |
| 7 | 83.7713 | 35.633 | 1.51872 / 64.02 |  |
| 8 | -1328.341 | 9.975 | air |  |
| 9 | 2057.521 | 8 | 1.59495 / 30.7 | asphere |
| 10 | 85.7104 | d10 | air | asphere |
| 11 | 257.6417 | 19 | 1.49354 / 57.34 | asphere |
| 12 | -178.9754 | 25.2767 | air | asphere |
| 13 | -69.6645 | 5 | 1.49354 / 57.34 | asphere |
| 14 | 466.9425 | d14 | air | asphere |
| 15 | infinity | 6.5 | 1.537 / 50 |  |
| 16 | infinity | 4.81 | 1.42 / 50 |  |
| 17 | infinity | 5.75 | 1.572 / 50 |  |
| 18 | infinity | 0.0024 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.3258 | -1.1621E-07 | -4.9544E-11 | 1.8681E-14 | -6.7047E-18 | 1.1303E-21 | -6.9308E-26 |
| 2 | 0 | 3.806E-09 | -6.2373E-12 | -2.5648E-15 | 2.7436E-18 | -5.4489E-22 | 6.9514E-26 |
| 3 | 0 | -3.2858E-08 | -4.796E-12 | -1.6998E-16 | 2.1168E-19 | 1.9367E-23 | -7.8372E-27 |
| 4 | 0 | 3.2858E-08 | 4.796E-12 | 1.6998E-16 | -2.1168E-19 | -1.9367E-23 | 7.8372E-27 |
| 9 | 0 | -1.8988E-07 | 7.9851E-11 | -2.8921E-14 | 5.4158E-18 | -5.061E-22 | -7.2986E-28 |
| 10 | 0 | 1.1973E-07 | 1.5072E-10 | -2.3489E-14 | 8.1292E-18 | 2.3668E-21 | -5.5905E-25 |
| 11 | 0 | 5.1476E-08 | 1.3917E-11 | -2.1354E-14 | 9.6526E-19 | 2.4004E-21 | -8.5472E-25 |
| 12 | 0 | 3.0763E-07 | -8.2701E-11 | -7.9401E-15 | 4.0372E-18 | -5.5063E-23 | -1.1513E-24 |
| 13 | 0 | 1.6025E-07 | -3.3837E-10 | 8.2317E-14 | 3.3406E-17 | -1.6682E-20 | 2.3173E-25 |
| 14 | 0 | -4.7193E-07 | -7.7318E-11 | 2.9802E-14 | -5.7967E-18 | 2.5949E-22 | -4.0005E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 140.2 | mm | 0.561 | printed | Table III in text.md |
| f_2 | focal length, position 2 | 2 | 140.9 | mm | 0.564 | printed | Table III in text.md |
| f_3 | focal length, position 3 | 3 | 139.4 | mm | 0.558 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As for Table I, the conic constant 1.3258 is taken for surface 1.
- The indices of the table are for green light (e line, 546 nm), the main color of the picture tube.
- The last printed thickness is almost zero: the picture lies on the inside of the glass plate of
  the tube. The distance of the screen is not printed. It is calculated so that the paraxial image
  lies on the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.

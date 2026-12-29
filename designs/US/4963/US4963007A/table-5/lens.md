# Projection television lens fully corrected for color, 6 lenses, f = 113.8 mm

- lens: US4963007A/table-5
- source: US4963007A
- example: Table V, in text.md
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
| 1 | 113.8 | 1102 | 18.98 | 22.09 |
| 2 | 114.9 | 1273 | 20.5 | 19.04 |
| 3 | 117.8 | 2271 | 24.81 | 10.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.208 | 26 | 1.49354 / 57.34 | asphere |
| 2 | 620.7167 | 6.2518 | air | asphere |
| 3 | -187.0779 | 8 | 1.59495 / 30.7 | asphere |
| 4 | 863.5535 | d4 | air | asphere |
| 5 | 87.2949 | 25.5 | 1.64128 / 55.19 |  |
| 6 | -198.4495 | 0.2 | air |  |
| 7 | 864.7596 | 8 | 1.59495 / 30.7 | asphere |
| 8 | 100.0126 | d8 | air | asphere |
| 9 | 164.8389 | 14 | 1.49354 / 57.34 | asphere |
| 10 | -543.7059 | 43.8086 | air | asphere |
| 11 | -53.9053 | 4 | 1.49354 / 57.34 | asphere |
| 12 | -61 | 8.7 | 1.439 / 55 |  |
| 13 | infinity | 6.5 | 1.539 / 59 |  |
| 14 | infinity | -0.0003 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.7138E-08 | -2.6219E-11 | 2.3371E-14 | -4.0549E-18 | -5.7581E-22 | 3.7161E-25 |
| 2 | 0 | -2.8674E-07 | 3.0963E-11 | 1.4473E-14 | 1.6963E-17 | -8.4215E-21 | 3.6035E-25 |
| 3 | 0 | 4.2304E-07 | 6.6225E-11 | -8.9951E-15 | -6.1368E-18 | -1.2988E-21 | 1.42E-25 |
| 4 | 0 | 1.0031E-06 | 8.3141E-11 | 2.8007E-14 | -2.0575E-17 | 4.4543E-21 | 2.7305E-24 |
| 7 | 0 | -6.3512E-08 | 1.5646E-10 | -8.7382E-14 | 3.0696E-17 | -9.3757E-21 | 1.1178E-24 |
| 8 | 0 | 3.1335E-07 | 2.5228E-10 | -7.7793E-14 | 4.1139E-17 | -9.916E-21 | 1.6425E-24 |
| 9 | 0 | 2.3544E-07 | -1.174E-10 | 5.3503E-14 | -3.4734E-17 | 2.6122E-22 | 4.5851E-24 |
| 10 | 0 | 1.569E-07 | -1.1252E-10 | 2.659E-14 | -2.7785E-17 | -6.5235E-21 | 7.1119E-24 |
| 11 | 0 | -1.1893E-06 | 5.8553E-10 | 2.9907E-14 | -2.5989E-17 | -2.2814E-20 | 1.3396E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 113.8 | mm | 0.455 | printed | Table V in text.md |
| f_2 | focal length, position 2 | 2 | 114.9 | mm | 0.46 | printed | Table V in text.md |
| f_3 | focal length, position 3 | 3 | 117.8 | mm | 0.471 | printed | Table V in text.md |
| magnification_1 | magnification, position 1 | 1 | -0.122 |  | 0.000488 | printed | Table VIII in text.md |
| magnification_2 | magnification, position 2 | 2 | -0.104 |  | 0.000416 | printed | Table VIII in text.md |
| magnification_3 | magnification, position 3 | 3 | -0.056 |  | 0.000224 | printed | Table VIII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays far from the axis (wider than about F/1.4) miss the focus by up to 25 mm. The patent gives no
  F-number for this lens, and one of the many asphere terms may be a misprint. They are kept as
  printed.
- The table leaves the radius of surface 13 empty. It is flat, as in the other tables.
- The indices of the table are for green light (e line, 546 nm), the main color of the picture tube.
- The last printed thickness is almost zero: the picture lies on the inside of the glass plate of
  the tube. The distance of the screen is not printed. It is calculated from the printed
  magnification. The paraxial image then lies a few tenths of a mm behind the plate, and rays
  further out meet on the plate itself.
- The table was read by an AI from the text of the patent and traced before it was taken.

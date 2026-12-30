# Projection lens for large panels with the g and h lines, 1.25 times larger, NA 0.1

- lens: US5903400A/embodiment-1
- source: US5903400A
- example: First example embodiment, Table 1, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: 3 glasses, index at 4 wavelengths
- configurations: 1
- object: finite
- magnification: -1.25
- numerical_aperture: 0.1
- wavelength_um: 0.4358
- reading: AI

## Description

A lens for the exposure of large plates such as displays, by Nikon. It makes the picture of the mask
1.25 times larger, with the two violet lines of a mercury lamp at the same time. Six groups of
lenses around a stop in the middle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The names of the glasses are made up. Their indices are printed for the g line (435.8 nm), the h
  line (404.7 nm), 440 nm and 400 nm.

## System

- Object at a distance of 80 from surface 1.
- Stop: not marked. Surface 27 is the only plane surface in air, so it is taken as the stop.
- Numerical aperture at the object 0.125.
- Field: image heights up to 84.875.
- Wavelengths: 0.4358, 0.4047 um. The main one is 0.4358 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.81691 | glass-3 |  |
| 2 | 338.95682 | 24.875 | air |  |
| 3 | -893.08361 | 22.44287 | glass-3 |  |
| 4 | infinity | 1.48395 | air |  |
| 5 | 1049.31469 | 29.71933 | glass-2 |  |
| 6 | -351.43057 | 1.85913 | air |  |
| 7 | 727.61675 | 34.51696 | glass-2 |  |
| 8 | -310.9221 | 1.55802 | air |  |
| 9 | 364.84716 | 25.83827 | glass-2 |  |
| 10 | infinity | 1.3508 | air |  |
| 11 | 185.71449 | 28.67838 | glass-2 |  |
| 12 | 800 | 22.09572 | glass-3 |  |
| 13 | 107.67666 | 40.147 | air |  |
| 14 | -500 | 15.41703 | glass-3 |  |
| 15 | 272.253 | 23.33603 | air |  |
| 16 | -169.0974 | 18.26282 | glass-2 |  |
| 17 | 143.47779 | 36.76231 | glass-3 |  |
| 18 | -250 | 1.68677 | air |  |
| 19 | 983.33488 | 23.0047 | glass-1 |  |
| 20 | -312.98052 | 1.64933 | air |  |
| 21 | 312.98052 | 22.93516 | glass-1 |  |
| 22 | -983.33488 | 3.5216 | air |  |
| 23 | 202.66348 | 24.03627 | glass-1 |  |
| 24 | -722.79745 | 6.97513 | air |  |
| 25 | -653.07482 | 15.38953 | glass-3 |  |
| 26 | 129.86355 | 62.90045 | air |  |
| 27 | infinity | 15.02228 | air | stop |
| 28 | -133.51933 | 14.18083 | glass-3 |  |
| 29 | -401.91139 | 8.6861 | air |  |
| 30 | -294.58018 | 16.70832 | glass-3 |  |
| 31 | -192.02766 | 1.72629 | air |  |
| 32 | 993.73123 | 23.12689 | glass-1 |  |
| 33 | -247.40613 | 1.4068 | air |  |
| 34 | 407.75914 | 24.67504 | glass-1 |  |
| 35 | -407.75914 | 1.40727 | air |  |
| 36 | 247.40613 | 23.13179 | glass-1 |  |
| 37 | -993.73123 | 1.72306 | air |  |
| 38 | 222.88565 | 31.47297 | glass-3 |  |
| 39 | -222.88565 | 17.90477 | glass-2 |  |
| 40 | 140.97182 | 40.24244 | air |  |
| 41 | -399.976 | 13.56265 | glass-3 |  |
| 42 | 399.976 | 61.31498 | air |  |
| 43 | -123.94475 | 16.21135 | glass-3 |  |
| 44 | infinity | 23.86349 | glass-2 |  |
| 45 | -200 | 16.03261 | air |  |
| 46 | -120.46228 | 30.91324 | glass-3 |  |
| 47 | infinity | 2.5317 | air |  |
| 48 | infinity | 38.53972 | glass-2 |  |
| 49 | -239.64548 | 1.62976 | air |  |
| 50 | 1500 | 30.838351 | glass-2 |  |
| 51 | -374.52736 | 1.835351 | air |  |
| 52 | 316.24749 | 34.751061 | glass-2 |  |
| 53 | -1500 | 1.425081 | air |  |
| 54 | 1500 | 28.403021 | glass-2 |  |
| 55 | infinity | 14.9385 | air |  |
| 56 | -576.38311 | 24.19169 | glass-3 |  |
| 57 | infinity | 97.34315 | air |  |

| material | 0.4358 um | 0.4047 um | 0.44 um | 0.4 um |
|---|---|---|---|---|
| glass-1 | 1.480884 | 1.483290 | 1.480605 | 1.483701 |
| glass-2 | 1.594224 | 1.600939 | 1.593458 | 1.602110 |
| glass-3 | 1.603377 | 1.607780 | 1.602862 | 1.608531 |

Refractive index at each wavelength, from the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 1.25 |  | 0.005 | printed | text |
| na_image | numerical aperture at the image | axis | 0.1 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 97.34315 | mm | 0.389 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it lies between the third and the fourth group of lenses, where this
  surface is.
- The text has a few broken numbers, repaired with the trace. Rows that show only one index have the
  glass with that index.
- With the h line the light on the axis has a path difference of 0.012 wavelength.
- Aperture: the numerical aperture 0.1 at the image is printed. The one at the object is this times
  the magnification.
- Field: the radius of the exposure area is printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

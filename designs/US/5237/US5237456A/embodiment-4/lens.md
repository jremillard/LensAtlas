# Projection lens for a television tube, 135.2 mm

- lens: US5237456A/embodiment-4
- source: US5237456A
- example: Fourth embodiment, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.03
- magnification: -0.05
- wavelength_um: 0.546
- reading: AI

## Description

A lens for projection television, by Pioneer, from the patent "Projection lens". It throws the
picture of a bright one-color tube on a large screen. Glass and plastic lenses share the work, and a
cemented or close pair of two kinds of glass corrects the colors. The table runs from the screen to
the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm), as the patent says.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2873.5 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- F-number 1.03 (focal length divided by entrance pupil diameter).
- Field: object heights up to 1270.
- Image: surface 17, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.445 | 23.93 | 1.49037 / 58.2 | asphere |
| 2 | 429.377 | 1 | air |  |
| 3 | 74.862 | 6 | 1.49037 / 58.2 | asphere |
| 4 | 71.846 | 31.32 | air |  |
| 5 | -445.934 | 4 | 1.58557 / 30.0 |  |
| 6 | 84.458 | 31.54 | 1.49037 / 58.2 |  |
| 7 | 4413.017 | 1 | air | asphere |
| 8 | 100.64 | 29.67 | 1.58913 / 61.3 |  |
| 9 | -309.463 | 1 | air |  |
| 10 | 227.188 | 9.08 | 1.58913 / 61.3 |  |
| 11 | 705.373 | 13.17 | air |  |
| 12 | 437.044 | 10 | 1.48928 / 58.5 |  |
| 13 | 1398.595 | 37.18 | air | asphere |
| 14 | -50.915 | 5 | 1.48874 / 58.2 | asphere |
| 15 | -65 | 15 | 1.43660 / 63.8 | cooling liquid |
| 16 | infinity | 14.1 | 1.55206 / 57.0 | glass of the tube |
| 17 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.939E-07 | -5.5931E-12 | 5.0354E-16 | 3.2444E-19 |
| 3 | 0 | -5.4609E-07 | -3.6923E-12 | -3.9201E-14 | 2.8825E-18 |
| 7 | 0 | -1.586E-07 | -9.5835E-11 | 2.291E-14 | -3.485E-18 |
| 13 | 0 | 4.9521E-07 | -3.1526E-10 | 2.2888E-13 | -6.4687E-17 |
| 14 | 0 | -3.3219E-07 | -1.6638E-11 | 1.4466E-13 | 3.6326E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 0.6 | printed | last distance of the table |
| magnification | magnification | paraxial | -0.05 |  | 0.001 | printed | conditions for all embodiments: 20 times |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15: the patent prints the index 1.54660. All other embodiments have the liquid 1.43660
  with the same Abbe number, and with it the magnification is 0.050 as in the others. So 1.43660 is
  used here.
- Asphere: a term of surface 1 is printed as -55931 x 10^-11, without its decimal point. It is
  -0.55931 x 10^-11.
- Focal length: not printed. The table gives 135.2 mm.
- The tube face at the end of the table is curved with a radius of -350 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Magnification, F-number and field: the text gives them for all embodiments together: 20 times,
  F/1.03 or less, a screen of 254 cm in diagonal.

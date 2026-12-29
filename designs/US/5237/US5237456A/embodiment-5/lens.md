# Projection lens for a television tube, 133.8 mm

- lens: US5237456A/embodiment-5
- source: US5237456A
- example: Fifth embodiment, in text.md
- type: projection lens
- elements: 8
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

- Object at a distance of 2827.53 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number 1.03 (focal length divided by entrance pupil diameter).
- Field: object heights up to 1270.
- Image: surface 15, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.569 | 25 | 1.49037 / 58.2 | asphere |
| 2 | 329.71 | 2.69 | air |  |
| 3 | 94.738 | 6 | 1.49037 / 58.2 | asphere |
| 4 | 91.89 | 21.61 | air |  |
| 5 | 1476.01 | 4 | 1.58557 / 30.0 |  |
| 6 | 78.085 | 26.55 | 1.49037 / 58.2 |  |
| 7 | 322.36 | 1 | air | asphere |
| 8 | 113.538 | 33.87 | 1.58913 / 61.3 |  |
| 9 | -160.161 | 31.18 | air |  |
| 10 | -442.04 | 10 | 1.48928 / 58.5 |  |
| 11 | -131.533 | 31.5 | air | asphere |
| 12 | -65.636 | 5 | 1.62004 / 36.3 |  |
| 13 | -150 | 15 | 1.43660 / 63.8 | cooling liquid |
| 14 | infinity | 14.1 | 1.55206 / 57.0 | glass of the tube |
| 15 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.5954E-08 | -7.4753E-12 | 1.8701E-15 | 3.2032E-21 |
| 3 | 0 | -3.6755E-07 | -5.6833E-12 | -2.2046E-14 | 2.4472E-18 |
| 7 | 0 | 4.8342E-08 | -6.8339E-12 | -6.2994E-15 | 1.623E-18 |
| 11 | 0 | 6.8692E-08 | 3.2993E-11 | -1.1425E-14 | 3.3152E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 0.86 | printed | last distance of the table |
| magnification | magnification | paraxial | -0.05 |  | 0.001 | printed | conditions for all embodiments: 20 times |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 133.8 mm.
- The tube face at the end of the table is curved with a radius of -350 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Magnification, F-number and field: the text gives them for all embodiments together: 20 times,
  F/1.03 or less, a screen of 254 cm in diagonal.

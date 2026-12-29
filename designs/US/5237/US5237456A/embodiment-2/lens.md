# Projection lens for a television tube, 133.8 mm

- lens: US5237456A/embodiment-2
- source: US5237456A
- example: Second embodiment, in text.md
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

- Object at a distance of 2816.1 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number 1.03 (focal length divided by entrance pupil diameter).
- Field: object heights up to 1270.
- Image: surface 15, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.356 | 21.43 | 1.49037 / 58.2 | asphere |
| 2 | 400.932 | 10.89 | air |  |
| 3 | 93.672 | 6 | 1.49037 / 58.2 | asphere |
| 4 | 90.576 | 22.09 | air |  |
| 5 | -13689.826 | 4 | 1.58557 / 30.0 |  |
| 6 | 78.121 | 26.61 | 1.49037 / 58.2 |  |
| 7 | 455.269 | 1 | air | asphere |
| 8 | 117.5 | 31.98 | 1.58913 / 61.3 |  |
| 9 | -155.635 | 28.82 | air |  |
| 10 | -480.479 | 10 | 1.48928 / 58.5 |  |
| 11 | -145.335 | 31.5 | air | asphere |
| 12 | -57.948 | 5 | 1.48874 / 58.2 | asphere |
| 13 | -65 | 15 | 1.43660 / 63.8 | cooling liquid |
| 14 | infinity | 14.1 | 1.55206 / 57.0 | glass of the tube |
| 15 | -350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.2623E-08 | -5.178E-12 | 1.733E-15 | 3.7008E-20 |
| 3 | 0 | -3.8011E-07 | -1.2848E-11 | -2.934E-14 | 3.5475E-18 |
| 7 | 0 | 1.2836E-08 | -1.9602E-11 | -4.313E-15 | 1.4965E-18 |
| 11 | 0 | 3.8203E-08 | -1.2903E-11 | 7.2437E-15 | -1.6859E-18 |
| 12 | 0 | 2.0996E-08 | 9.1967E-12 | 1.0826E-14 | 5.7428E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 14.1 | mm | 0.88 | printed | last distance of the table |
| magnification | magnification | paraxial | -0.05 |  | 0.001 | printed | conditions for all embodiments: 20 times |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 133.8 mm.
- The tube face at the end of the table is curved with a radius of -350 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Magnification, F-number and field: the text gives them for all embodiments together: 20 times,
  F/1.03 or less, a screen of 254 cm in diagonal.

# Projection lens, 6 elements, 66.766 to 67.76 mm

- lens: US5812326A/table-1
- source: US5812326A
- example: Table 1 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 66.766 to 67.76
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 6
elements and 5 aspheric surfaces. The focal length is 66.766 to 67.76 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: the last surface. It is the picture panel, behind its cover glass.

| position | focal length | object distance | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 67.76 | 627.13 | 31.37 | 107.85 | 0 |
| 2 | 66.766 | 1011.03 | 32.47 | 105.06 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.19 | 6.5 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 43.702 | 63.36 | air | asphere |
| 3 | 127.16 | 6.7 | 1.84666 / 23.9 | element 2 |
| 4 | -3310.8 | d4 | air |  |
| 5 | -58.885 | 5.02 | 1.80518 / 25.4 | element 3 |
| 6 | 133.19 | 14.07 | 1.743 / 49.2 | element 4 |
| 7 | -70.768 | 0.21 | air |  |
| 8 | 388 | 15.12 | 1.49018 / 57.8 | element 5, asphere |
| 9 | -60.35 | d9 | air | asphere |
| 10 | infinity | 2 | 1.49018 / 57.8 | element 6 |
| 11 | -76.601 | 10 | air | Fresnel surface, asphere |
| 12 | infinity | 3 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.68008E-06 | -4.5337E-10 | 3.8916E-14 | 3.4661E-18 |
| 2 | 0 | 1.43764E-06 | 4.5771E-10 | -3.3399E-13 | -7.208E-17 |
| 8 | 0 | -7.5045E-07 | 7.8154E-11 | 9.2553E-15 | 9.6013E-19 |
| 9 | 0 | 3.49218E-07 | -6.5679E-11 | 6.2783E-14 | 1.7727E-17 |
| 11 | -5.2348 | -2.3533E-07 | -2.0619E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67.76 | mm | 0.271 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the first embodiment.
- Surface 11 is the Fresnel lens of the patent: light meets it at its vertex plane and is bent as if
  the surface had the slope of the curve at that height. The curve is given by the radius and the
  aspheric terms.
- The object is the screen. Its distance is calculated so that the image falls on the last surface,
  where the text has the picture panel.
- Focal lengths: the patent gives them for the e line (546.1 nm), although the indices are those of
  the d line. With the indices at the e line the first lens group has 453.10 mm (printed 453.1) and
  the whole lens 67.76 mm (printed 67.76).
- The patent prints the curvature c of the aspheres also as a number; all agree with the radii.
- The magnifications are -10.1 and -16.0 (screen to panel); the text says 10 and 16.
- The text prints a_6 of surface 1 as -0.45337 x 10^9; the exponent has lost its minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.

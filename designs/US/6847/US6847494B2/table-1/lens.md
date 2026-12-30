# Magnifier for a small display, 2 aspheric elements and a diffractive surface, 13 mm

- lens: US6847494B2/table-1
- source: US6847494B2
- example: Table 1, figure 1
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.56
- reading: AI

## Description

A plastic magnifying lens of about 20 times for looking at a tiny electronic display, by Kodak. Two
lenses are enough because a fine pattern of rings on one surface bends the light too and cancels the
color errors. The gap in front of the display has room for a beam splitter that lights it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 560 nm, first order. At another wavelength λ the path is φ λ / 560. A
  negative C2 focuses. The patent names the terms C_1 to C_4.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Field: not given in the lens table.
- Image: surface 9, sphere with the radius -30.5417.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17 | air | eye |
| 2 | 6 | 3.71 | 1.492 / 57.8 | element 1, asphere |
| 3 | 16.4892 | 1.9 | air |  |
| 4 | -22.2252 | 2.972 | 1.590 / 30.8 | element 2, diffractive |
| 5 | -11.1436 | 2.443 | air | asphere |
| 6 | infinity | 0.33 | 1.550 / 55.0 | plate |
| 7 | infinity | 4.635 | air |  |
| 8 | infinity | 0.725 | 1.570 / 55.0 | cover glass |
| 9 | -30.5417 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.895273E-04 | 9.0649168E-06 | -9.3959591E-07 | 3.5556391E-08 | -5.7183989E-10 |
| 5 | 0 | 7.9693786E-04 | 1.6847998E-06 | 2.4127936E-06 | -1.7226572E-07 | 6.5623726E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -4.1201300E-03 | 7.9681500E-05 | -3.4626700E-06 | 1.0702500E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | at 560 nm | 0.725 | mm | 0.06 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the "diaphragm" of the table, 17 mm in front of the lens, where the eye is.
- The last row of the table, a curved surface behind the cover glass, is the curved picture surface
  that the text describes. It fits: near the axis the light meets within 0.06 mm of it.
- Field: at least 10 degrees to each side.
- The indexes are used as printed for 560 nm, without saying for which color they are.
- The table was read by an AI from the text of the patent and traced before it was taken.

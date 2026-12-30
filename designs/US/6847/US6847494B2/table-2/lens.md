# Magnifier for a small display, 2 aspheric elements and a diffractive surface, 13 mm

- lens: US6847494B2/table-2
- source: US6847494B2
- example: Table 2, figure 2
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
| 2 | 6.229 | 3.851 | 1.492 / 57.8 | element 1 |
| 3 | 24.7271 | 1.807 | air | asphere |
| 4 | -13.0221 | 2.946 | 1.590 / 30.8 | element 2, diffractive |
| 5 | -9.1459 | 2.594 | air | asphere |
| 6 | infinity | 0.33 | 1.550 / 55.0 | plate |
| 7 | infinity | 4.635 | air |  |
| 8 | infinity | 0.725 | 1.570 / 55.0 | cover glass |
| 9 | -30.5417 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.2788255E-04 | -5.1777047E-06 | 4.8822016E-07 | -4.8083647E-08 | 3.6767183E-10 |
| 5 | 0 | 6.4198372E-04 | -1.125364E-05 | 3.5968081E-06 | -2.1871596E-07 | 7.4093706E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -4.0642900E-03 | 7.1551200E-05 | -3.7315500E-06 | 1.6224100E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | at 560 nm | 0.725 | mm | 0.06 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the "diaphragm" of the table, 17 mm in front of the lens, where the eye is.
- The last row of the table, a curved surface behind the cover glass, is the curved picture surface
  that the text describes. It fits: near the axis the light meets within 0.06 mm of it.
- Field: at least 10 degrees to each side.
- The indexes are used as printed for 560 nm, without saying for which color they are.
- The curvature of surface 2 of the table is printed 0.4044146, with the radius 24.7271 beside it. A
  zero is missing: 1 / 24.7271 = 0.04044.
- The table was read by an AI from the text of the patent and traced before it was taken.

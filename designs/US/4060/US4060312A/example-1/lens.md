# Copier lens that the light passes twice, 189 mm, F/5, with a mirror at the back

- lens: US4060312A/example-1
- source: US4060312A
- example: the only table (FIG. 2)
- type: copying lens
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 5.02
- half_field_deg: 25.92
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a copying machine. The light goes through a glass plate and three lenses, is reflected by
the silvered back of the last one and goes through all of them again. So four elements work like
eight, and the picture lies beside the original. One element is plastic with two aspheric faces. By
Bell & Howell.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives the aspheric faces with a formula of its own: Z = (K (H² - Z²) + 2 (A H⁴ + B H⁶ +
  C H⁸)) / (2 (1 - K Z)), which means Z = K (H² + Z²)/2 + A H⁴ + B H⁶ + C H⁸ with K = 1/radius. The
  terms A4 to A12 here are the same curve written as a series.

## System

- Object at a distance of 332.29 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number 5.02 (for an object far away).
- Half field: 25.92 degrees.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.969 | 1.522 / 59.5 | L1 |
| 2 | sphere | infinity | 0.254 | air |  |
| 3 | sphere | 339.3694 | 7.8486 | 1.755 / 27.6 | L2 |
| 4 | sphere | 204.9399 | 0.5842 | air |  |
| 5 | even asphere | 104.149144 | 8.2296 | 1.490 / 57.4 | L3 |
| 6 | even asphere | 101.964236 | 21.7424 | air |  |
| 7 | sphere | 238.887 | 4.2164 | 1.589 / 61.3 | L4 |
| 8 | sphere | -994.791 | -4.2164 | mirror | rear face of L4 |
| 9 | sphere | 238.887 | -21.7424 | air | L4 again |
| 10 | even asphere | 101.964236 | -8.2296 | 1.490 / 57.4 | L3 again |
| 11 | even asphere | 104.149144 | -0.5842 | air |  |
| 12 | sphere | 204.9399 | -7.8486 | 1.755 / 27.6 | L2 again |
| 13 | sphere | 339.3694 | -0.254 | air |  |
| 14 | sphere | infinity | -5.969 | 1.522 / 59.5 | L1 again |
| 15 | sphere | infinity | -343.7763 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.646862E-06 | -7.556268E-10 | 4.878519E-13 | 4.075874E-17 | -7.304585E-21 |
| 6 | 0 | -2.679504E-06 | -6.145071E-10 | 6.152593E-13 | 4.487892E-17 | -1.148999E-20 |
| 10 | 0 | -2.679504E-06 | -6.145071E-10 | 6.152593E-13 | 4.487892E-17 | -1.148999E-20 |
| 11 | 0 | -2.646862E-06 | -7.556268E-10 | 4.878519E-13 | 4.075874E-17 | -7.304585E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 188.94 | mm | 0.756 | printed | text (8) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- In the table of the patent a plus sign means a convex face and a minus sign a concave face. So the
  rear faces R4, R6 and R8 have the opposite sign here.
- The distance of the original is not printed. It is calculated so that the picture lies at the
  printed distance S6. The magnification is then -1.03. Original and picture lie on the same side of
  the lens, on both sides of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.

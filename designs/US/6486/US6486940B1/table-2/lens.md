# Lithography lens with a beam splitter and an aspheric mirror for 193 nm, NA 0.75

- lens: US6486940B1/table-2
- source: US6486940B1
- example: Second embodiment, Tables 2 and 2A, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.24998
- numerical_aperture: 0.75
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Silicon Valley Group (SVG). The light
goes through five lenses, a flat mirror and three more lenses into a beam splitter, which sends it
to an aspheric concave mirror. It comes back through the beam splitter and five small lenses focus
it on the wafer. Lenses of fused silica, those near the wafer of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.5602 and CaF2 1.5014548.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 71.0257 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.18748.
- Field: image heights up to 13.24.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6 | SiO2 | element 112 |
| 2 | sphere | infinity | 6.0014 | air |  |
| 3 | sphere | infinity | 17.8788 | SiO2 | element 114 |
| 4 | sphere | -1637.51 | 9.1702 | air |  |
| 5 | sphere | -433.0968 | 29.3027 | SiO2 | element 116 |
| 6 | sphere | 2598.0412 | 28.9382 | air |  |
| 7 | sphere | -5578.3482 | 29.8579 | SiO2 | element 118 |
| 8 | sphere | -382.9273 | 16.6017 | air |  |
| 9 | sphere | -189.0676 | 18 | SiO2 | element 120 |
| 10 | sphere | -239.8621 | 1.5014 | air |  |
| 11 | sphere | 259.603 | 37.8249 | SiO2 | element 122 |
| 12 | sphere | -2163.768 | 86.0743 | air |  |
| 13 | sphere | infinity | -64.0738 | mirror | flat mirror, drawn straight |
| 14 | sphere | -200.8102 | -28.2406 | SiO2 | element 126 |
| 15 | sphere | -363.2248 | -48.516 | air |  |
| 16 | even asphere | 173.5734432632 | -30.2428 | SiO2 | element 128 |
| 17 | sphere | 215.5519 | -2.0011 | air |  |
| 18 | sphere | -718.0642 | -12.106 | SiO2 | element 130 |
| 19 | sphere | -142.9228 | -23.8197 | air |  |
| 20 | sphere | infinity | -91 | SiO2 | element 131 |
| 21 | sphere | infinity | 91 | mirror | beam splitter, turns the light, drawn straight |
| 22 | sphere | infinity | 1.7156 | air |  |
| 23 | sphere | infinity | 6 | SiO2 | element 134 |
| 24 | sphere | infinity | 25.1737 | air |  |
| 25 | even asphere | -346.6492879824 | -25.1737 | mirror | element 136 |
| 26 | sphere | infinity | -6 | SiO2 | element 134 |
| 27 | sphere | infinity | -1.7156 | air |  |
| 28 | sphere | infinity | -91 | SiO2 | element 131 |
| 29 | sphere | infinity | -68 | SiO2 | element 131 |
| 30 | sphere | infinity | -1.7156 | air |  |
| 31 | sphere | infinity | -4.4503 | SiO2 | element 138 |
| 32 | sphere | infinity | -0.5 | air |  |
| 33 | sphere | -366.1837 | -22.613 | CaF2 | element 140 |
| 34 | sphere | 259.6264 | -0.5 | air |  |
| 35 | sphere | -85.8999 | -19.0232 | CaF2 | element 142 |
| 36 | sphere | -176.3075 | -0.5 | air |  |
| 37 | sphere | -86.4495 | -15.3239 | CaF2 | element 144 |
| 38 | sphere | -64.6738 | -5.518 | air |  |
| 39 | sphere | -100.7188 | -31.1363 | CaF2 | element 146 |
| 40 | sphere | -180.9651 | -1.2329 | air |  |
| 41 | sphere | -138.0675 | -5.2755 | CaF2 | element 148 |
| 42 | sphere | -502.9595 | -1 | air |  |
| 43 | sphere | infinity | -0.9 | SiO2 | element 149 |
| 44 | sphere | infinity | -2.3 | air |  |
| 45 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.5602; CaF2 is calcium fluoride with the index 1.5014548. A
mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 0 | 3.60293E-09 | -4.18487E-13 | -4.80164E-17 | 1.86225E-20 | -5.22691E-24 | 8.72143E-28 | -7.89947E-32 | 2.97093E-36 |
| 25 | 0 | 1.74269E-09 | 1.17255E-13 | 6.94898E-18 | -2.48358E-22 | 7.1058E-26 | -5.8668E-30 | 3.49595E-34 | -6.83625E-39 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | -2.3 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. Lenses of this kind have parallel middle rays on the
  image side. With the stop at surface 28 they reach the image nearly straight, so that is the best
  guess.
- The index is not printed. 1.5602 for fused silica and 1.50145 for calcium fluoride at 193.3 nm are
  used, which give the smallest path difference.
- The parts of the beam splitter that touch are joined here: the mirror surface lies inside the
  glass.
- The patent turns the light twice, with a flat mirror and in the beam splitter. Its table is drawn
  straight here, without the angles.
- A plate behind the reticle, one at the concave mirror and one behind the beam splitter are
  quarter-wave plates. They are flat plates here.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the field on the wafer, 26 mm x 5 mm, with its middle on the axis.
- Magnification: the text says "approximately 4 to 1". The value is calculated from the table.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

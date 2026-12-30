# Lithography lens with a beam splitter and an aspheric mirror for 193 nm, NA 0.75

- lens: US6486940B1/table-3
- source: US6486940B1
- example: Third embodiment, Tables 3 and 3A, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.24996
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
- Numerical aperture at the object 0.18747.
- Field: image heights up to 13.24.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6 | SiO2 | element 212 |
| 2 | sphere | infinity | 5.9995 | air |  |
| 3 | sphere | infinity | 17.8788 | SiO2 | element 214 |
| 4 | sphere | -1637.51 | 4.5575 | air |  |
| 5 | sphere | -1237.3096 | 19.5803 | SiO2 | element 216 |
| 6 | even asphere | 260.4512578493 | 7.4171 | air |  |
| 7 | sphere | 364.2097 | 25.6054 | SiO2 | element 218 |
| 8 | sphere | -674.523 | 25.3077 | air |  |
| 9 | sphere | -185.3015 | 30.8746 | SiO2 | element 220 |
| 10 | sphere | -283.9553 | 1.5004 | air |  |
| 11 | sphere | 332.0965 | 42.12 | SiO2 | element 222 |
| 12 | sphere | -480.2185 | 100.073 | air |  |
| 13 | sphere | infinity | -64.0738 | mirror | flat mirror, drawn straight |
| 14 | sphere | -197.3304 | -30 | SiO2 | element 226 |
| 15 | sphere | -362.9388 | -38.3129 | air |  |
| 16 | even asphere | 244.6872285501 | -30.2428 | SiO2 | element 228 |
| 17 | sphere | 303.693 | -2 | air |  |
| 18 | sphere | -686.9764 | -19.1575 | SiO2 | element 230 |
| 19 | sphere | -140.3749 | -25.213 | air |  |
| 20 | sphere | infinity | -91 | SiO2 | element 231 |
| 21 | sphere | infinity | 91 | mirror | beam splitter, turns the light, drawn straight |
| 22 | sphere | infinity | 1.7156 | air |  |
| 23 | sphere | infinity | 6 | SiO2 | element 234 |
| 24 | sphere | infinity | 23.4104 | air |  |
| 25 | even asphere | -344.6469436709 | -23.4104 | mirror | element 236 |
| 26 | sphere | infinity | -6 | SiO2 | element 234 |
| 27 | sphere | infinity | -1.7156 | air |  |
| 28 | sphere | infinity | -91 | SiO2 | element 231 |
| 29 | sphere | infinity | -68 | SiO2 | element 231 |
| 30 | sphere | infinity | -1.7156 | air |  |
| 31 | sphere | infinity | -4.4503 | SiO2 | element 238 |
| 32 | sphere | infinity | -0.5 | air |  |
| 33 | sphere | -294.387 | -22.3559 | CaF2 | element 240 |
| 34 | sphere | 285.2516 | -0.5 | air |  |
| 35 | sphere | -90.0227 | -15.3841 | CaF2 | element 242 |
| 36 | sphere | -143.4682 | -0.5 | air |  |
| 37 | sphere | -86.3937 | -16.8094 | CaF2 | element 244 |
| 38 | even asphere | -67.7253951946 | -4.2386 | air |  |
| 39 | sphere | -91.3982 | -35.1077 | CaF2 | element 246 |
| 40 | even asphere | -245.3433825983 | -1.2404 | air |  |
| 41 | sphere | -193.8008 | -5.2755 | CaF2 | element 248 |
| 42 | sphere | -584.4706 | -1 | air |  |
| 43 | sphere | infinity | -0.9 | SiO2 | element 249 |
| 44 | sphere | infinity | -2.3 | air |  |
| 45 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.5602; CaF2 is calcium fluoride with the index 1.5014548. A
mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -5.74812E-09 | 1.78952E-13 | 3.56502E-18 | -4.29928E-22 | 1.07476E-25 | -7.13558E-30 | 0 | 0 |
| 16 | 0 | 3.46415E-09 | -2.46236E-13 | 2.98339E-21 | 3.46678E-21 | -1.1476E-24 | 1.97684E-28 | -1.7444E-32 | 6.27538E-37 |
| 25 | 0 | 1.61839E-09 | 1.11129E-13 | 5.08685E-18 | -5.96371E-23 | 5.45877E-26 | -5.30479E-30 | 3.27535E-34 | -5.74203E-39 |
| 38 | 0 | 6.79788E-08 | 2.28037E-11 | 4.76211E-15 | 2.35042E-18 | -3.36512E-22 | 2.71804E-25 | 0 | 0 |
| 40 | 0 | -1.85475E-07 | -5.95105E-11 | 2.46369E-14 | -3.41676E-17 | 2.68515E-25 | 1.36619E-30 | 0 | 0 |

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
- The distance between surface 12 and the flat mirror is missing in the table, both in the text and
  in the claims. With 100.073 the image lies at the printed -2.3, the magnification is 0.2500 and
  the path difference is far below one wavelength. So this value is taken.
- Correction: the term E of the concave mirror is printed as 5.45877E-23. The other embodiments have
  about 6E-26 there, and only E-26 works.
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
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

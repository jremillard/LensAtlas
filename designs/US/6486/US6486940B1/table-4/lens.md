# Lithography lens with a beam splitter and an aspheric mirror for 157 nm, NA 0.75

- lens: US6486940B1/table-4
- source: US6486940B1
- example: Fourth embodiment, Tables 4 and 4A, FIG. 5, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Silicon Valley Group (SVG). The light
goes through five lenses, a flat mirror and three more lenses into a beam splitter, which sends it
to an aspheric concave mirror. It comes back through the beam splitter and five small lenses focus
it on the wafer. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.5587.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 71.0257 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.24.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6 | CaF2 | element 312 |
| 2 | sphere | infinity | 5.9971 | air |  |
| 3 | sphere | infinity | 17.8788 | CaF2 | element 314 |
| 4 | sphere | -1637.51 | 6.8555 | air |  |
| 5 | sphere | -601.0743 | 19.353 | CaF2 | element 316 |
| 6 | sphere | 337.2385 | 39.1414 | air |  |
| 7 | sphere | 372.9672 | 35.0514 | CaF2 | element 318 |
| 8 | sphere | -444.4615 | 17.576 | air |  |
| 9 | sphere | -238.7418 | 33.508 | CaF2 | element 320 |
| 10 | sphere | -374.7892 | 1.5026 | air |  |
| 11 | sphere | 271.2372 | 41.9745 | CaF2 | element 322 |
| 12 | sphere | -2141.5952 | 85.7471 | air |  |
| 13 | sphere | infinity | -64.0738 | mirror | flat mirror, drawn straight |
| 14 | sphere | -218.7966 | -30 | CaF2 | element 326 |
| 15 | sphere | -378.3046 | -41.2869 | air |  |
| 16 | even asphere | 210.2231518757 | -30.2428 | CaF2 | element 328 |
| 17 | sphere | 331.4015 | -2.0021 | air |  |
| 18 | sphere | -473.092 | -15.0066 | CaF2 | element 330 |
| 19 | sphere | -138.9426 | -25.4542 | air |  |
| 20 | sphere | infinity | -91.9338 | CaF2 | element 331 |
| 21 | sphere | infinity | 91.9338 | mirror | beam splitter, turns the light, drawn straight |
| 22 | sphere | infinity | 1.7156 | air |  |
| 23 | sphere | infinity | 6 | CaF2 | element 334 |
| 24 | sphere | infinity | 23.2891 | air |  |
| 25 | even asphere | -366.97517046 | -23.2891 | mirror | element 326 |
| 26 | sphere | infinity | -6 | CaF2 | element 334 |
| 27 | sphere | infinity | -1.7156 | air |  |
| 28 | sphere | infinity | -91.9336 | CaF2 | element 331 |
| 29 | sphere | infinity | -68 | CaF2 | element 331 |
| 30 | sphere | infinity | -1.7156 | air |  |
| 31 | sphere | infinity | -4.4503 | CaF2 | element 328 |
| 32 | sphere | infinity | -0.5 | air |  |
| 33 | sphere | -379.1353 | -21.8077 | CaF2 | element 340 |
| 34 | sphere | 304.9678 | -0.5 | air |  |
| 35 | sphere | -94.2814 | -17.3319 | CaF2 | element 342 |
| 36 | sphere | -162.6972 | -1.08 | air |  |
| 37 | sphere | -115.8596 | -20.5225 | CaF2 | element 344 |
| 38 | sphere | -73.3964 | -3.8075 | air |  |
| 39 | sphere | -92.235 | -42.4471 | CaF2 | element 346 |
| 40 | sphere | -218.2297 | -1.1466 | air |  |
| 41 | sphere | -155.2317 | -5.2755 | CaF2 | element 348 |
| 42 | sphere | -656.3405 | -1 | air |  |
| 43 | sphere | infinity | -0.9 | CaF2 | element 349 |
| 44 | sphere | infinity | -2.3 | air |  |
| 45 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5587. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 0 | 8.25386E-09 | -1.36412E-13 | -4.41072E-17 | 2.29567E-20 | -6.72654E-24 | 1.13058E-27 | -1.00992E-31 | 3.72128E-36 |
| 25 | 0 | 1.82601E-09 | 9.56998E-14 | 6.16098E-18 | -4.25832E-22 | 8.51395E-26 | -7.80032E-30 | 4.75429E-34 | -1.14164E-38 |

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
- Correction: the distance to the concave mirror is printed as 23.9891 on the way there and 23.2891
  on the way back. With 23.2891 for both, image and magnification are right.
- The index is not printed. 1.5587 for calcium fluoride at 157.63 nm is used, which give the
  smallest path difference.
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
  differences of about 0.3 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

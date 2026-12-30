# Lithography lens for a mirror reticle, with a beam splitter and a concave mirror, 193 nm

- lens: US6590718B2/table-1
- source: US6590718B2
- example: Table 1, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 33
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25001
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The reticle is a mirror
and not transparent, so the light that illuminates it has to come from the same side. A beam
splitter in the lens lets it in. Behind the first lenses the light goes through another beam
splitter to a concave mirror and back and then through a long row of small lenses to the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.5603261 and CaF2 1.5014548.

## System

- Object at a distance of 35 from surface 1.
- Stop: not given in the text. Use surface 70. No expected value depends on it.
- Numerical aperture at the object 0.16251.
- Field: object heights up to 28.7.
- Image: surface 84, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | SiO2 |  |
| 3 | sphere | -356.062 | 157.474 | air |  |
| 4 | sphere | 452.317 | 20 | SiO2 |  |
| 5 | sphere | -207.509 | 15.494 | air |  |
| 6 | sphere | infinity | 46 | SiO2 |  |
| 7 | sphere | infinity | -46 | mirror | beam splitter or flat mirror, drawn straight |
| 8 | sphere | infinity | -11.45 | air |  |
| 9 | sphere | 714.294 | -10 | SiO2 |  |
| 10 | sphere | -233.153 | -14.054 | air |  |
| 11 | sphere | 11257.823 | -7.32 | SiO2 |  |
| 12 | sphere | 5681.927 | -0.268 | air |  |
| 13 | sphere | -294.458 | -29.996 | SiO2 |  |
| 14 | sphere | 2624.912 | -21.086 | air |  |
| 15 | sphere | 118.55 | -6.001 | SiO2 |  |
| 16 | sphere | 372.661 | -9.646 | air |  |
| 17 | sphere | 89.532 | -6 | SiO2 |  |
| 18 | sphere | 220.679 | -3.804 | air |  |
| 19 | sphere | 134.415 | 3.804 | mirror | concave mirror |
| 20 | sphere | 220.679 | 6 | SiO2 |  |
| 21 | sphere | 89.532 | 9.646 | air |  |
| 22 | sphere | 372.661 | 6.001 | SiO2 |  |
| 23 | sphere | 118.55 | 21.086 | air |  |
| 24 | sphere | 2624.912 | 29.996 | SiO2 |  |
| 25 | sphere | -294.458 | 0.268 | air |  |
| 26 | sphere | 5681.927 | 7.32 | SiO2 |  |
| 27 | sphere | 11257.823 | 14.054 | air |  |
| 28 | sphere | -233.153 | 10 | SiO2 |  |
| 29 | sphere | 714.294 | 11.45 | air |  |
| 30 | sphere | infinity | 46 | SiO2 |  |
| 31 | sphere | infinity | 46 | SiO2 |  |
| 32 | sphere | infinity | 0 | air |  |
| 33 | sphere | infinity | 11 | air |  |
| 34 | sphere | -6197.721 | 20 | SiO2 |  |
| 35 | sphere | -220.469 | 289.683 | air |  |
| 36 | sphere | infinity | -35 | mirror | beam splitter or flat mirror, drawn straight |
| 37 | sphere | -283.115 | -27.145 | SiO2 |  |
| 38 | sphere | 291.549 | -0.1 | air |  |
| 39 | sphere | -169.09 | -12.856 | SiO2 |  |
| 40 | sphere | -2565.582 | -24.512 | air |  |
| 41 | sphere | 380.926 | -6 | SiO2 |  |
| 42 | sphere | 3955.807 | -18.476 | air |  |
| 43 | sphere | 360.725 | -6 | SiO2 |  |
| 44 | sphere | 890.059 | -2.724 | air |  |
| 45 | sphere | -179.574 | -11.56 | SiO2 |  |
| 46 | sphere | -339.907 | -16.696 | air |  |
| 47 | sphere | -147.863 | -16.313 | SiO2 |  |
| 48 | sphere | -65.738 | -18.352 | air |  |
| 49 | sphere | 103.683 | -7.718 | SiO2 |  |
| 50 | sphere | 197.447 | -2.785 | air |  |
| 51 | sphere | 111.947 | -15 | SiO2 |  |
| 52 | sphere | 106.337 | -38.908 | air |  |
| 53 | sphere | -152.812 | -22.411 | SiO2 |  |
| 54 | sphere | 194.07 | -0.375 | air |  |
| 55 | sphere | -199.667 | -7.318 | SiO2 |  |
| 56 | sphere | -93.343 | -30.485 | air |  |
| 57 | sphere | 89.838 | -7.125 | SiO2 |  |
| 58 | sphere | 197.82 | -35.859 | air |  |
| 59 | sphere | -713.001 | -13.228 | SiO2 |  |
| 60 | sphere | 274.158 | -0.375 | air |  |
| 61 | sphere | -106.26 | -6.375 | SiO2 |  |
| 62 | sphere | -76.991 | -18.206 | air |  |
| 63 | sphere | -207.243 | -16.125 | SiO2 |  |
| 64 | sphere | 265.977 | -0.375 | air |  |
| 65 | sphere | -105.982 | -6.938 | SiO2 |  |
| 66 | sphere | -70.15 | -5.07 | air |  |
| 67 | sphere | -110.355 | -11.25 | SiO2 |  |
| 68 | sphere | -337.355 | -1.5 | air |  |
| 69 | sphere | infinity | 0 | air |  |
| 70 | sphere | -83.054 | -13.5 | SiO2 |  |
| 71 | sphere | -64.019 | -0.1 | air |  |
| 72 | sphere | -60.89 | -13.5 | SiO2 |  |
| 73 | sphere | -102.44 | -0.101 | air |  |
| 74 | sphere | -65.466 | -8.393 | SiO2 |  |
| 75 | sphere | -75.287 | -0.523 | air |  |
| 76 | sphere | -74.115 | -10.249 | SiO2 |  |
| 77 | sphere | -48.411 | -4.972 | air |  |
| 78 | sphere | -70.661 | -26.25 | SiO2 |  |
| 79 | sphere | 135.365 | -0.038 | air |  |
| 80 | sphere | -38.281 | -23.828 | CaF2 |  |
| 81 | sphere | -41.066 | -0.038 | air |  |
| 82 | sphere | -46.927 | -9.292 | CaF2 |  |
| 83 | sphere | 187.5 | -5.625 | air |  |
| 84 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.5603261; CaF2 is calcium fluoride with the index 1.5014548. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface of the table |  | -5.625 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. Lenses of this kind have parallel middle rays on the
  image side. With the stop at surface 70 they reach the image nearly straight, so that is the best
  guess.
- The index is not printed. 1.56033 for fused silica and 1.50145 for calcium fluoride at 193.3 nm
  are used, and the path difference is 0.05 wavelength with them.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: not printed for this table. The text gives "greater than 0.5" and 0.65 to 0.8 for such
  lenses. 0.65 at the image is taken.
- Field: the greatest object height of Table 2.
- Magnification: calculated from the table, not printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.05 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

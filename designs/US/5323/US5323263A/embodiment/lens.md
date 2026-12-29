# Off-axis lithography lens with two concave mirrors for 193 nm, NA 0.52

- lens: US5323263A/embodiment
- source: US5323263A
- example: The specific embodiment, its table and FIG. 1, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.52
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for chip making, by Nikon Precision. The light passes two groups of
lenses twice, each in front of a concave mirror, and uses only a ring outside the axis. So no lens
has to be cut and no beam splitter is needed. An image is made in between.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 153 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.13.
- Field: image heights up to 12.5.
- Image: surface 50, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -173.46 | 34.94 | SiO2 |  |
| 2 | sphere | -583.83 | 1.32 | air |  |
| 3 | sphere | -612.37 | 33.81 | SiO2 |  |
| 4 | sphere | 9348.44 | 52.67 | air |  |
| 5 | sphere | -428.3 | 40.93 | CaF2 |  |
| 6 | sphere | -272.31 | 0.07 | air |  |
| 7 | sphere | -4463.59 | 84.98 | CaF2 |  |
| 8 | sphere | -307.47 | 366.93 | air |  |
| 9 | sphere | infinity | -60 | mirror | flat mirror, drawn straight |
| 10 | sphere | 1564.95 | -35.09 | SiO2 |  |
| 11 | sphere | 763.73 | -349.21 | air |  |
| 12 | sphere | 1068.8 | 349.21 | mirror | concave mirror |
| 13 | sphere | 763.73 | 35.09 | SiO2 |  |
| 14 | sphere | 1564.95 | 5.5 | air |  |
| 15 | sphere | infinity | 10.03 | air | stop |
| 16 | sphere | -166.48 | 22.01 | SiO2 |  |
| 17 | sphere | 123.58 | 6.67 | air |  |
| 18 | sphere | 433.27 | 16.77 | CaF2 |  |
| 19 | sphere | -194.82 | 0.53 | air |  |
| 20 | sphere | 130.16 | 42.24 | CaF2 |  |
| 21 | sphere | -147.54 | 2.9 | air |  |
| 22 | sphere | -123.86 | 13.9 | SiO2 |  |
| 23 | sphere | 126.71 | 0.06 | air |  |
| 24 | sphere | 126.8 | 42.92 | CaF2 |  |
| 25 | sphere | -122.03 | 5.95 | air |  |
| 26 | sphere | 152.27 | 39.66 | SiO2 |  |
| 27 | sphere | 93.1 | 248.96 | air |  |
| 28 | sphere | infinity | 0 | mirror | flat mirror, drawn straight |
| 29 | sphere | 1697.31 | -42.98 | CaF2 |  |
| 30 | sphere | 234.64 | -0.03 | air |  |
| 31 | sphere | -977.41 | -32.13 | CaF2 |  |
| 32 | sphere | 712.21 | -299.77 | air |  |
| 33 | sphere | 292.38 | -22.46 | CaF2 |  |
| 34 | sphere | -41452.45 | -159.75 | air |  |
| 35 | sphere | 545.98 | 159.75 | mirror | concave mirror |
| 36 | sphere | -41452.45 | 22.46 | CaF2 |  |
| 37 | sphere | 292.38 | 299.77 | air |  |
| 38 | sphere | 712.21 | 32.13 | CaF2 |  |
| 39 | sphere | -977.41 | 0.03 | air |  |
| 40 | sphere | 234.64 | 42.98 | CaF2 |  |
| 41 | sphere | 1697.31 | 35 | air |  |
| 42 | sphere | 89.94 | 30.38 | SiO2 |  |
| 43 | sphere | 64.79 | 1.94 | air |  |
| 44 | sphere | 67.58 | 41.81 | CaF2 |  |
| 45 | sphere | 238.06 | 0.06 | air |  |
| 46 | sphere | 119.03 | 7.03 | SiO2 |  |
| 47 | sphere | 49.97 | 1.97 | air |  |
| 48 | sphere | 48.6 | 24.19 | CaF2 |  |
| 49 | sphere | 371.17 | 20.59 | air |  |
| 50 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.52 |  | 0.0052 | printed | text |
| image | paraxial image behind the last surface of the table |  | 20.59 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thicknesses 22.46 and 159.75 of the surfaces 33 and 34 are printed without the
  minus sign that the light on its way back needs. With the minus sign the magnification is 0.2500
  and the image is where the table says.
- The patent does not print the indices. Those of fused silica and calcium fluoride at 193.4 nm from
  US5694241A are used, and the table works with them.
- The table has only two decimals. That is enough for the one wavelength of path difference that is
  left.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.52 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent plots a ring with the diameter 25 mm in the image. Another sentence says about
  25 mm from the axis, which may be the same ring.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.

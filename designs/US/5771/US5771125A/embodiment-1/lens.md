# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6

- lens: US5771125A/embodiment-1
- source: US5771125A
- example: Example embodiment 1, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 26
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a beam
splitter to a concave mirror and back, and is then turned out of its way. The table is straight, so
the beam splitter has its glass thickness and the turn is not in the table. Lenses of fused silica
and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.4 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 69.317 from surface 1.
- Stop: surface 30.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 59, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -241.215 | 30.21 | SiO2 | L11 |
| 2 | sphere | -192.915 | 0.992 | air |  |
| 3 | sphere | -203.766 | 18.19 | CaF2 | L12 |
| 4 | sphere | 888.211 | 44.298 | air |  |
| 5 | sphere | 1065.344 | 33.409 | SiO2 | L13 |
| 6 | sphere | -432.641 | 0.5 | air |  |
| 7 | sphere | 2789.031 | 25 | SiO2 | L14 |
| 8 | sphere | -473.262 | 0.5 | air |  |
| 9 | sphere | 475.495 | 22 | SiO2 | L15 |
| 10 | sphere | 301.189 | 8.463 | air |  |
| 11 | sphere | 412.538 | 27.926 | SiO2 | L16 |
| 12 | sphere | -861.774 | 130 | air |  |
| 13 | sphere | infinity | -50.075 | mirror | FM |
| 14 | sphere | -838.94 | -17.871 | CaF2 | L21 |
| 15 | sphere | -214.86 | -11.842 | air |  |
| 16 | sphere | -2242.134 | -20 | SiO2 | L22 |
| 17 | sphere | -208.41 | -25 | air |  |
| 18 | sphere | infinity | -180 | SiO2 | BS |
| 19 | sphere | infinity | -2 | air |  |
| 20 | sphere | infinity | -12 | SiO2 | PP1 |
| 21 | sphere | infinity | -10 | air |  |
| 22 | sphere | 699.953 | 10 | mirror | CM |
| 23 | sphere | infinity | 12 | SiO2 | PP1 |
| 24 | sphere | infinity | 2 | air |  |
| 25 | sphere | infinity | 90 | SiO2 | BS |
| 26 | sphere | infinity | -90 | mirror | BS, partially reflecting surface S |
| 27 | sphere | infinity | -2 | air |  |
| 28 | sphere | infinity | -10 | SiO2 | PP2 |
| 29 | sphere | infinity | -25 | air |  |
| 30 | sphere | infinity | -25 | air | AS |
| 31 | sphere | 294.701 | -15 | SiO2 | L31 |
| 32 | sphere | -617.167 | -0.5 | air |  |
| 33 | sphere | -610.392 | -40.411 | CaF2 | L32 |
| 34 | sphere | 177.447 | -0.85 | air |  |
| 35 | sphere | 175.279 | -17 | SiO2 | L33 |
| 36 | sphere | -432.375 | -2.395 | air |  |
| 37 | sphere | -515.718 | -41.031 | CaF2 | L34 |
| 38 | sphere | 249.959 | -0.5 | air |  |
| 39 | sphere | -540.929 | -25.465 | CaF2 | L35 |
| 40 | sphere | 1034.968 | -0.5 | air |  |
| 41 | sphere | -225.345 | -30.014 | CaF2 | L36 |
| 42 | sphere | -870.019 | -0.503 | air |  |
| 43 | sphere | -157.845 | -44.222 | CaF2 | L37 |
| 44 | sphere | -1273.53 | -0.5 | air |  |
| 45 | sphere | -1267.133 | -18 | SiO2 | L38 |
| 46 | sphere | -342.866 | -0.5 | air |  |
| 47 | sphere | -128.815 | -36.728 | CaF2 | L39 |
| 48 | sphere | -1917.391 | -0.728 | air |  |
| 49 | sphere | -2288.628 | -15.129 | SiO2 | L310 |
| 50 | sphere | -74.28 | -6.241 | air |  |
| 51 | sphere | -94.414 | -35.27 | CaF2 | L311 |
| 52 | sphere | -332.716 | -0.5 | air |  |
| 53 | sphere | -197.634 | -27.127 | SiO2 | L312 |
| 54 | sphere | -560.29 | -1 | air |  |
| 55 | sphere | infinity | -3 | SiO2 | PP3 |
| 56 | sphere | infinity | -1 | air |  |
| 57 | sphere | infinity | -3 | SiO2 | PP4 |
| 58 | sphere | infinity | -16 | air |  |
| 59 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | -16 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thickness of surface 52 is printed as -5.000. Only -0.500 gives the printed image,
  and then the path difference is below a tenth of a wavelength.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the largest height in the plots.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

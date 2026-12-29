# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6

- lens: US5694241A/embodiment-2
- source: US5694241A
- example: Second embodiment, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a beam
splitter to a concave mirror and back, and is then turned out of its way. The table is straight, so
the beam splitter has its glass thickness and the turn is not in the table. An image is made in
between. All lenses are of fused silica and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.4 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 206.194 from surface 1.
- Stop: surface 32.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 51, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -730.441 | 30 | SiO2 |  |
| 2 | sphere | -302.928 | 4.657 | air |  |
| 3 | sphere | 265.869 | 40 | SiO2 |  |
| 4 | sphere | 305.215 | 373.987 | air |  |
| 5 | sphere | infinity | 190 | SiO2 |  |
| 6 | sphere | infinity | 35.128 | air |  |
| 7 | sphere | -194.144 | 20 | SiO2 |  |
| 8 | sphere | -1440.408 | 94.762 | air |  |
| 9 | sphere | -387.896 | -94.762 | mirror | concave mirror |
| 10 | sphere | -1440.408 | -20 | SiO2 |  |
| 11 | sphere | -194.144 | -35.128 | air |  |
| 12 | sphere | infinity | -190 | SiO2 |  |
| 13 | sphere | infinity | -236.433 | air |  |
| 14 | sphere | -607.213 | -35 | CaF2 |  |
| 15 | sphere | 430.362 | -5 | air |  |
| 16 | sphere | 670.375 | -20 | SiO2 |  |
| 17 | sphere | 888.244 | -44.811 | air |  |
| 18 | sphere | -299.512 | -15 | SiO2 |  |
| 19 | sphere | -214.161 | -148.534 | air |  |
| 20 | sphere | -485.84 | -20 | SiO2 |  |
| 21 | sphere | -207.182 | -5 | air |  |
| 22 | sphere | -209.67 | -35 | CaF2 |  |
| 23 | sphere | 551.618 | -491.952 | air |  |
| 24 | sphere | 4130.37 | -45.6 | SiO2 |  |
| 25 | sphere | 362.364 | -12 | air |  |
| 26 | sphere | 248.616 | -17.1 | SiO2 |  |
| 27 | sphere | 662.143 | -0.57 | air |  |
| 28 | sphere | -706.743 | -30 | SiO2 |  |
| 29 | sphere | -422.409 | -10 | air |  |
| 30 | sphere | -481.701 | -45.985 | CaF2 |  |
| 31 | sphere | 1521.7 | -265.591 | air |  |
| 32 | sphere | infinity | -10.919 | air | stop |
| 33 | sphere | -7977.613 | -60 | SiO2 |  |
| 34 | sphere | 574.523 | -1.368 | air |  |
| 35 | sphere | -4657.727 | -47.88 | SiO2 |  |
| 36 | sphere | 716.625 | -0.684 | air |  |
| 37 | sphere | -277.94 | -52 | CaF2 |  |
| 38 | sphere | 3179.88 | -10.32 | air |  |
| 39 | sphere | 667.602 | -20 | SiO2 |  |
| 40 | sphere | -468.367 | -0.684 | air |  |
| 41 | sphere | -209.087 | -57 | CaF2 |  |
| 42 | sphere | 7010.9 | -4.17 | air |  |
| 43 | sphere | 1426.6 | -20 | SiO2 |  |
| 44 | sphere | -180.418 | -4.8 | air |  |
| 45 | sphere | -208.577 | -44.4 | CaF2 |  |
| 46 | sphere | 712.163 | -0.684 | air |  |
| 47 | sphere | -207.093 | -68.4 | SiO2 |  |
| 48 | sphere | -213.466 | -4.8 | air |  |
| 49 | sphere | -172.836 | -82.08 | CaF2 |  |
| 50 | sphere | 1159.26 | -15.333 | air |  |
| 51 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | -15.333 | mm | 0.061 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out the flat mirror that only turns the light, since it does not matter for the
  design.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 30.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

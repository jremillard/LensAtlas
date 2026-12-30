# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.6

- lens: US5694241A/embodiment-3
- source: US5694241A
- example: Third embodiment, Table 3, in text.md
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

- Object at a distance of 173.32 from surface 1.
- Stop: surface 32.
- Numerical aperture at the object 0.15.
- Field: image heights up to 15.3.
- Image: surface 51, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 581.368 | 30 | SiO2 |  |
| 2 | sphere | -391.135 | 11.36 | air |  |
| 3 | sphere | 924.6 | 20 | SiO2 |  |
| 4 | sphere | 269.179 | 0.746 | air |  |
| 5 | sphere | 175.001 | 40 | SiO2 |  |
| 6 | sphere | 241.476 | 70.301 | air |  |
| 7 | sphere | infinity | 180 | SiO2 |  |
| 8 | sphere | infinity | 254.826 | air |  |
| 9 | sphere | -207.288 | 20 | SiO2 |  |
| 10 | sphere | -797.747 | 97.963 | air |  |
| 11 | sphere | -393.36 | -97.963 | mirror | concave mirror |
| 12 | sphere | -797.747 | -20 | SiO2 |  |
| 13 | sphere | -207.288 | -254.826 | air |  |
| 14 | sphere | infinity | -180 | SiO2 |  |
| 15 | sphere | infinity | -16.169 | air |  |
| 16 | sphere | -700.885 | -35 | SiO2 |  |
| 17 | sphere | 722.684 | -83.129 | air |  |
| 18 | sphere | -514.396 | -15 | SiO2 |  |
| 19 | sphere | -240.329 | -60.245 | air |  |
| 20 | sphere | -919.66 | -35 | SiO2 |  |
| 21 | sphere | 352.479 | -491.844 | air |  |
| 22 | sphere | -4123.923 | -40 | CaF2 |  |
| 23 | sphere | 355.068 | -15.767 | air |  |
| 24 | sphere | 193.083 | -17.1 | SiO2 |  |
| 25 | sphere | 651.781 | -4.199 | air |  |
| 26 | sphere | -3560.029 | -45.6 | CaF2 |  |
| 27 | sphere | 435.428 | -10.02 | air |  |
| 28 | sphere | -325.006 | -45.6 | CaF2 |  |
| 29 | sphere | 2283.31 | -12.525 | air |  |
| 30 | sphere | 677.099 | -50 | SiO2 |  |
| 31 | sphere | -327.839 | -52.774 | air |  |
| 32 | sphere | infinity | -62.953 | air | stop |
| 33 | sphere | 897.654 | -57 | SiO2 |  |
| 34 | sphere | 344.802 | -1.14 | air |  |
| 35 | sphere | -393.74 | -39.9 | CaF2 |  |
| 36 | sphere | 1030.22 | -0.57 | air |  |
| 37 | sphere | -259.99 | -40 | CaF2 |  |
| 38 | sphere | -1505.829 | -8 | air |  |
| 39 | sphere | 3309.44 | -17 | SiO2 |  |
| 40 | sphere | -396.541 | -0.57 | air |  |
| 41 | sphere | -170.438 | -47.5 | CaF2 |  |
| 42 | sphere | 3070.94 | -3.14 | air |  |
| 43 | sphere | 1740.29 | -17 | SiO2 |  |
| 44 | sphere | -156.254 | -2 | air |  |
| 45 | sphere | -162.182 | -40 | CaF2 |  |
| 46 | sphere | -914.393 | -0.57 | air |  |
| 47 | sphere | -152.174 | -57 | SiO2 |  |
| 48 | sphere | -63.377 | -2.85 | air |  |
| 49 | sphere | -65.057 | -68.4 | SiO2 |  |
| 50 | sphere | -615.935 | -11.333 | air |  |
| 51 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | -11.333 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out the flat mirror that only turns the light, since it does not matter for the
  design.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the exposure area on the wafer, 30.6 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

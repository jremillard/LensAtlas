# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.65

- lens: US6069749A/example-1
- source: US6069749A
- example: Working example 1, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 25
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a few
lenses, is turned by a flat mirror, and a beam splitter sends it to a concave mirror. On its way
back it passes the beam splitter and a last group of lenses. Lenses of fused silica and calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.56033 and CaF2 1.50146.

## System

- Object at a distance of 53.765 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.12.
- Image: surface 58, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 452.7156 | 27.74 | SiO2 |  |
| 2 | sphere | -141.7872 | 0.5 | air |  |
| 3 | sphere | -151.0406 | 20 | SiO2 |  |
| 4 | sphere | -245.853 | 12.008 | air |  |
| 5 | sphere | -177.211 | 20 | SiO2 |  |
| 6 | sphere | 367.7376 | 25.097 | air |  |
| 7 | sphere | -131.612 | 20 | SiO2 |  |
| 8 | sphere | 1314.838 | 26.715 | air |  |
| 9 | sphere | -159.9926 | 20.002 | SiO2 |  |
| 10 | sphere | -203.1269 | 1.495 | air |  |
| 11 | sphere | -839.6396 | 29.218 | SiO2 |  |
| 12 | sphere | -230.1293 | 0.58 | air |  |
| 13 | sphere | -13522.5101 | 32.564 | SiO2 |  |
| 14 | sphere | -317.7889 | 0.5 | air |  |
| 15 | sphere | 1253.7297 | 32.067 | SiO2 |  |
| 16 | sphere | -495.1945 | 130 | air |  |
| 17 | sphere | infinity | -120 | mirror | flat mirror, drawn straight |
| 18 | sphere | 559.1748 | -20 | SiO2 |  |
| 19 | sphere | 363.9048 | -70 | air |  |
| 20 | sphere | infinity | -85 | SiO2 |  |
| 21 | sphere | infinity | 85 | mirror | flat mirror (beam splitter), drawn straight |
| 22 | sphere | infinity | 3.5 | air |  |
| 23 | sphere | -2201.1136 | 20 | SiO2 |  |
| 24 | sphere | 353.4924 | 21.257 | air |  |
| 25 | sphere | -675.8569 | -21.257 | mirror | concave mirror |
| 26 | sphere | 353.4924 | -20 | SiO2 |  |
| 27 | sphere | -2201.1136 | -3.5 | air |  |
| 28 | sphere | infinity | -85 | SiO2 |  |
| 29 | sphere | infinity | -85 | SiO2 |  |
| 30 | sphere | infinity | -0.5 | air |  |
| 31 | sphere | -1162.8281 | -20 | SiO2 |  |
| 32 | sphere | -221.5658 | -11.01 | air |  |
| 33 | sphere | -371.6982 | -38.075 | CaF2 |  |
| 34 | sphere | 220.2687 | -6.077 | air |  |
| 35 | sphere | 180.8486 | -50 | SiO2 |  |
| 36 | sphere | 1209.7202 | -0.5 | air |  |
| 37 | sphere | -691.0671 | -50 | SiO2 |  |
| 38 | sphere | 982.7157 | -10 | air |  |
| 39 | sphere | infinity | -10 | air |  |
| 40 | sphere | -808.9152 | -31.672 | CaF2 |  |
| 41 | sphere | 286.8298 | -8.572 | air |  |
| 42 | sphere | 210 | -25 | SiO2 |  |
| 43 | sphere | -731.9759 | -0.5 | air |  |
| 44 | sphere | -553.6404 | -36.275 | CaF2 |  |
| 45 | sphere | 325.2309 | -0.5 | air |  |
| 46 | sphere | 2335.0558 | -25 | SiO2 |  |
| 47 | sphere | -444.2185 | -2.516 | air |  |
| 48 | sphere | -482.819 | -37.178 | CaF2 |  |
| 49 | sphere | 342.2166 | -0.5 | air |  |
| 50 | sphere | -300 | -28.36 | CaF2 |  |
| 51 | sphere | 2097.0095 | -0.5 | air |  |
| 52 | sphere | -140.1576 | -46.939 | CaF2 |  |
| 53 | sphere | -578.8826 | -9.388 | air |  |
| 54 | sphere | 1142.7162 | -50 | SiO2 |  |
| 55 | sphere | 2461.6913 | -0.5 | air |  |
| 56 | sphere | -278.7428 | -50 | SiO2 |  |
| 57 | sphere | -878.9521 | -22.097 | air |  |
| 58 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033; CaF2 is calcium fluoride with the index 1.50146. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | -22.097 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thickness of surface 43 is printed as 0.500, without the minus sign of its
  neighbors.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the slit on the wafer, 25 mm x 8 mm, with its middle on the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

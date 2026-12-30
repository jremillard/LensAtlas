# Catadioptric lithography lens for 193.4 nm, 4 times smaller, NA 0.6

- lens: US6646797B2/example-2
- source: US6646797B2
- example: Working Example 2, Table 4, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride (fluorite) and barium fluoride
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.6
- object_field_mm: 144
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for the exposure machines that print computer chips, by Nikon, from the patent
"Exposure apparatus and method". Lenses, a beam splitter block and a concave mirror, without a
picture in between. All lenses are fluoride crystals.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 193.4 nm, the wavelength of the laser, as
  printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 179.836818 from surface 1.
- Stop: not given. Use surface 17. No expected value depends on it.
- Numerical aperture at the object 0.15.
- Field: image heights up to 18.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -10250.79431 | 30 | CaF2 | patent surface 1 |
| 2 | sphere | -717.04267 | 2.438719 | air | patent surface 2 |
| 3 | sphere | 383.49011 | 51 | BaF2 | patent surface 3 |
| 4 | sphere | -285.17312 | 1.469515 | air | patent surface 4 |
| 5 | sphere | -280.61345 | 18 | CaF2 | patent surface 5 |
| 6 | even asphere | 355.18016 | 268.88908 | air | patent surface 6 |
| 7 | sphere | -2851.14242 | 20 | CaF2 | patent surface 7 |
| 8 | even asphere | 511.8239 | 272.939367 | air | patent surface 8 |
| 9 | even asphere | -869.71671 | 65 | CaF2 | patent surface 9 |
| 10 | sphere | -327.57872 | 1.173164 | air | patent surface 10 |
| 11 | sphere | -1190.29881 | 40 | CaF2 | patent surface 11 |
| 12 | sphere | -642.56168 | 1 | air | patent surface 12 |
| 13 | sphere | infinity | 320 | CaF2 | patent surface 13 |
| 14 | sphere | infinity | 40.965577 | air | patent surface 14 |
| 15 | even asphere | -347.83226 | 20 | CaF2 | patent surface 15 |
| 16 | sphere | -800.36628 | 20.432301 | air | patent surface 16 |
| 17 | even asphere | -638.57219 | -20.432301 | mirror | concave mirror M1, patent surface 17 |
| 18 | sphere | -800.36628 | -20 | CaF2 | patent surface 18 |
| 19 | even asphere | -347.83226 | -40.965577 | air | patent surface 19 |
| 20 | sphere | infinity | -160 | CaF2 | patent surface 20 |
| 21 | sphere | infinity | 160 | mirror | half mirror in the beam splitter, drawn straight, patent surface 21 |
| 22 | sphere | infinity | 1 | air | patent surface 22 |
| 23 | sphere | 250.00239 | 37 | CaF2 | patent surface 23 |
| 24 | sphere | 1835.59656 | 6 | air | patent surface 24 |
| 25 | even asphere | -5396.89224 | 15 | BaF2 | patent surface 25 |
| 26 | sphere | 1137.05237 | 1 | air | patent surface 26 |
| 27 | even asphere | 268.20043 | 30 | CaF2 | patent surface 27 |
| 28 | sphere | 2667.15845 | 1 | air | patent surface 28 |
| 29 | sphere | 170.52979 | 120.218554 | CaF2 | patent surface 29 |
| 30 | even asphere | 1480.11693 | 10.000001 | air | patent surface 30 |
| 31 | sphere | infinity |  |  | image |

Index at 193.4 nm, as printed: CaF2 1.501265, BaF2 1.569285. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.254955 | 2.88011E-09 | 1.97315E-14 | 3.06816E-18 | 0 |
| 8 | -0.112951 | -8.65512E-11 | -6.71998E-16 | -6.70423E-19 | 0 |
| 9 | -0.925654 | -4.54939E-10 | -4.4529E-15 | -3.76839E-20 | 0 |
| 15 | 0.05363 | 8.69858E-10 | 2.40907E-15 | 2.29343E-19 | 1.01423E-24 |
| 17 | -0.111428 | 3.54531E-10 | 3.76023E-16 | 7.15525E-20 | 0 |
| 19 | 0.05363 | 8.69858E-10 | 2.40907E-15 | 2.29343E-19 | 1.01423E-24 |
| 25 | 172.76878 | -3.81884E-10 | -8.59147E-14 | 3.45931E-18 | -6.28469E-23 |
| 27 | 0.129701 | 3.53753E-09 | 1.54211E-13 | 4.12201E-19 | -5.83718E-23 |
| 30 | 2095.961373 | 1.73519E-07 | -4.05184E-10 | 4.75715E-13 | -3.14679E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | -0.25 |  | 0.001 | printed | text |
| bf | paraxial image from the last surface of the table |  | 10.000001 | mm | 0.02 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light on the axis meets within less than 0.1 waves at the best focus.
- The beam splitter is one block of fluorite. The light goes through it to the concave mirror and
  comes back to its half-transparent face, surface 21, which is drawn straight.
- Field: image heights of 14 to 18 mm are those of the printed curves.
- Stop: the text does not name a stop for this example. The concave mirror, surface 17, is a natural
  place.
- The table was read by an AI from the text of the patent and traced before it was taken.

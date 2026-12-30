# Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8

- lens: US7030965B2/table-5
- source: US7030965B2
- example: Fifth embodiment, Table (5), FIG. 12, in text.md
- type: lithography, mirrors and lenses
- elements: 25
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.8
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 21 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 61 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.16.
- Field: image heights up to 18.
- Image: surface 50, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 211.2708 | 26.106514 | CaF2 |  |
| 2 | sphere | 459.51275 | 321.906829 | air |  |
| 3 | sphere | -213.95008 | 20 | CaF2 |  |
| 4 | sphere | -1566.75457 | 16.80282 | air |  |
| 5 | sphere | -284.67128 | -16.80282 | mirror | concave mirror |
| 6 | sphere | -1566.75457 | -20 | CaF2 |  |
| 7 | sphere | -213.95008 | -291.906829 | air |  |
| 8 | sphere | 1086.35493 | 358.70965 | mirror | concave mirror |
| 9 | sphere | 318.29494 | 44.86014 | CaF2 |  |
| 10 | sphere | -887.18127 | 1 | air |  |
| 11 | sphere | 171.70178 | 32.360508 | CaF2 |  |
| 12 | even asphere | 289.7117 | 292.761556 | air |  |
| 13 | sphere | -1680.12168 | -262.761555 | mirror | concave mirror |
| 14 | sphere | 417.88785 | 346.788846 | mirror | concave mirror |
| 15 | even asphere | -280.2777 | 23 | CaF2 |  |
| 16 | sphere | -181.49299 | 1 | air |  |
| 17 | sphere | 362.82014 | 70 | CaF2 |  |
| 18 | sphere | -416.73075 | 146.098155 | air |  |
| 19 | sphere | -156.85191 | 20 | CaF2 |  |
| 20 | sphere | 267.60016 | 1 | air |  |
| 21 | sphere | 187.76395 | 25.225435 | CaF2 |  |
| 22 | even asphere | 384.80207 | 2.961318 | air |  |
| 23 | sphere | 431.01527 | 41.508704 | CaF2 |  |
| 24 | sphere | -276.05667 | 1 | air |  |
| 25 | sphere | 308.47916 | 20 | CaF2 |  |
| 26 | sphere | 136.0101 | 20.206121 | air |  |
| 27 | sphere | 277.79256 | 21 | CaF2 |  |
| 28 | sphere | 333.4988 | 1 | air |  |
| 29 | sphere | 125.2788 | 25.793541 | CaF2 |  |
| 30 | even asphere | 216.27362 | 7.601524 | air |  |
| 31 | sphere | 154.24702 | 48.496542 | CaF2 |  |
| 32 | sphere | -544.19222 | 18.72223 | air |  |
| 33 | sphere | -285.23875 | 20 | CaF2 |  |
| 34 | sphere | -800.5158 | 10 | air |  |
| 35 | sphere | infinity | 13.059929 | air | diaphragm |
| 36 | even asphere | -322.7488 | 16 | CaF2 |  |
| 37 | sphere | -286.86928 | 1 | air |  |
| 38 | sphere | 164.94509 | 45.299315 | CaF2 |  |
| 39 | even asphere | -210.06061 | 2.81882 | air |  |
| 40 | sphere | -163.13416 | 15 | CaF2 |  |
| 41 | sphere | -369.63693 | 1 | air |  |
| 42 | sphere | 111.12796 | 27.284262 | CaF2 |  |
| 43 | even asphere | 1842.35594 | 1 | air |  |
| 44 | sphere | 92.2288 | 20 | CaF2 |  |
| 45 | sphere | 177.36266 | 1.236998 | air |  |
| 46 | sphere | 177.43094 | 16.861444 | CaF2 |  |
| 47 | sphere | 186.23389 | 1 | air |  |
| 48 | sphere | 165.56422 | 15 | CaF2 |  |
| 49 | sphere | -1131.06283 | 6 | air |  |
| 50 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.81313E-08 | 1.45718E-13 | -1.78341E-18 | 2.65148E-22 |
| 15 | 0 | -5.88707E-08 | -8.44226E-13 | -7.43823E-17 | -1.97114E-22 |
| 22 | 0 | -2.94829E-08 | 3.84432E-12 | -3.93756E-17 | -3.45603E-22 |
| 30 | 0 | 1.00809E-07 | 6.69526E-13 | -6.09327E-18 | 8.30042E-22 |
| 36 | 0 | -1.3785E-07 | -5.08803E-12 | -2.72924E-16 | -2.02953E-20 |
| 39 | 0 | -1.1153E-07 | 6.50079E-12 | 1.5756E-16 | -1.72336E-20 |
| 43 | 0 | 1.70111E-07 | -2.58296E-12 | 6.08232E-16 | 2.3216E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the aperture stop.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 20 x 5 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

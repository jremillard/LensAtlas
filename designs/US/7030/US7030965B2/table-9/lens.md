# Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845

- lens: US7030965B2/table-9
- source: US7030965B2
- example: Ninth embodiment, Table (9), FIG. 23, in text.md
- type: lithography, mirrors and lenses
- elements: 26
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.845
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 22 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: 3.2 behind surface 39, calculated.
- Numerical aperture at the object 0.21125.
- Field: image heights up to 18.
- Image: surface 53, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 991.47248 | 28.195143 | CaF2 |  |
| 2 | sphere | -267.50588 | 192.86633 | air |  |
| 3 | sphere | -212.01226 | 15 | CaF2 |  |
| 4 | sphere | -359.05656 | 7.43838 | air |  |
| 5 | sphere | -274.13902 | -7.43838 | mirror | concave mirror |
| 6 | sphere | -359.05656 | -15 | CaF2 |  |
| 7 | sphere | -212.01226 | -162.86633 | air |  |
| 8 | sphere | -2397.49986 | 215.30471 | mirror | convex mirror |
| 9 | sphere | 480.51853 | 46.865206 | CaF2 |  |
| 10 | sphere | -546.66851 | 1 | air |  |
| 11 | sphere | 379.33588 | 44.717026 | CaF2 |  |
| 12 | even asphere | -630.25132 | 422.571113 | air |  |
| 13 | sphere | -1860.74365 | -369.081141 | mirror | concave mirror |
| 14 | sphere | 136.07113 | -15 | CaF2 |  |
| 15 | sphere | 388.51075 | -8.489972 | air |  |
| 16 | sphere | 269.57337 | 8.489972 | mirror | concave mirror |
| 17 | sphere | 388.51075 | 15 | CaF2 |  |
| 18 | sphere | 136.07113 | 399.081141 | air |  |
| 19 | even asphere | -368.26543 | 30 | CaF2 |  |
| 20 | sphere | -253.70093 | 1 | air |  |
| 21 | sphere | -2467.7384 | 30 | CaF2 |  |
| 22 | sphere | -400.60099 | 68.350972 | air |  |
| 23 | sphere | 171.28983 | 44.279149 | CaF2 |  |
| 24 | sphere | -3312.88121 | 44.77 | air |  |
| 25 | sphere | -448.65736 | 20 | CaF2 |  |
| 26 | even asphere | 168.02309 | 10 | air |  |
| 27 | sphere | 170.42305 | 25.208415 | CaF2 |  |
| 28 | sphere | 769.81302 | 99.804041 | air |  |
| 29 | sphere | -1652.36364 | 20 | CaF2 |  |
| 30 | sphere | 132.90519 | 15.026016 | air |  |
| 31 | sphere | 530.9862 | 70 | CaF2 |  |
| 32 | sphere | 452.64324 | 1 | air |  |
| 33 | sphere | 177.34168 | 25 | CaF2 |  |
| 34 | even asphere | 415.6635 | 1 | air |  |
| 35 | sphere | 138.37477 | 47.565338 | CaF2 |  |
| 36 | sphere | -654.96909 | 10 | air |  |
| 37 | sphere | -2112.93849 | 34.994222 | CaF2 |  |
| 38 | sphere | -411.84982 | 16.215559 | air |  |
| 39 | even asphere | -4467.59569 | 16 | CaF2 |  |
| 40 | sphere | 568.03899 | 1 | air |  |
| 41 | sphere | 359.65731 | 20.527531 | CaF2 |  |
| 42 | sphere | -5233.89502 | 5 | air |  |
| 43 | sphere | 146.1936 | 42.262782 | CaF2 |  |
| 44 | even asphere | -225.18468 | 5.392886 | air |  |
| 45 | sphere | -155.97378 | 15 | CaF2 |  |
| 46 | sphere | -257.64593 | 1 | air |  |
| 47 | sphere | 87.50795 | 24.651827 | CaF2 |  |
| 48 | even asphere | 221.10625 | 1 | air |  |
| 49 | sphere | 83.17065 | 29.222819 | CaF2 |  |
| 50 | sphere | 263.21163 | 4 | air |  |
| 51 | sphere | 149.89321 | 16.010949 | CaF2 |  |
| 52 | sphere | 1461.12239 | 6 | air |  |
| 53 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 2.69991E-08 | -5.10706E-13 | 1.10177E-17 | -1.23713E-22 |
| 19 | 0 | 1.2143E-08 | -1.46728E-13 | 1.26272E-19 | 8.94134E-24 |
| 26 | 0 | 6.91903E-08 | 1.02075E-12 | 9.83473E-17 | 1.17306E-21 |
| 34 | 0 | 9.93275E-08 | 2.4038E-12 | 3.01051E-17 | -2.15154E-21 |
| 39 | 0 | -1.40256E-07 | -7.85178E-12 | -3.23968E-16 | -1.50679E-20 |
| 44 | 0 | -1.003E-07 | 1.14834E-11 | -3.84285E-16 | -1.39887E-21 |
| 48 | 0 | 2.00382E-07 | -7.94777E-12 | 3.61073E-15 | -1.38717E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. In the lenses where the table names it,
  the stop lies so that the side of the wafer is telecentric, to a few millimeters. A ray that
  arrives parallel to the axis was traced back from the wafer. It crosses the axis 3.2 mm behind
  surface 39, so the stop is taken there.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 4 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

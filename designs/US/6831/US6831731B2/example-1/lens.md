# Lithography lens with a concave mirror for 157 nm, NA 0.84

- lens: US6831731B2/example-1
- source: US6831731B2
- example: Working example 1, Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 25
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.84
- wavelength_um: 0.1576244
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. The light goes through a few lenses to a
concave mirror and back, and makes images on the way. Two flat mirrors turn it to the last group of
lenses, which focuses it on the wafer. All lenses are of calcium fluoride. The patent turns the
crystals of the lenses against each other so that they do not split the light by its polarization.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.624 nm, the wavelength of the patent: CaF2 1.5593067.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 180.6367 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.21.
- Field: image heights up to 13.7.
- Image: surface 57, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 338.1128 | 43.1828 | CaF2 |  |
| 2 | sphere | -344.9356 | 1 | air |  |
| 3 | even asphere | -599.9988 | 18 | CaF2 |  |
| 4 | sphere | -750 | 3.8448 | air |  |
| 5 | sphere | -3025 | 33.661 | CaF2 |  |
| 6 | sphere | -248.3324 | 52.8928 | air |  |
| 7 | sphere | 123.3512 | 50 | CaF2 |  |
| 8 | even asphere | 137.9069 | 94.2897 | air |  |
| 9 | sphere | -79.1554 | 50 | CaF2 |  |
| 10 | sphere | -622.2967 | 11.3371 | air |  |
| 11 | sphere | -184.1414 | 33.8374 | CaF2 |  |
| 12 | sphere | -113.4803 | 14.3635 | air |  |
| 13 | sphere | -449.4836 | 38.4631 | CaF2 |  |
| 14 | sphere | -145.4454 | 1 | air |  |
| 15 | sphere | 990.395 | 35.4539 | CaF2 |  |
| 16 | sphere | -266.8459 | 13.1001 | air |  |
| 17 | sphere | 230.4657 | 43.1276 | CaF2 |  |
| 18 | even asphere | 905.8792 | 86 | air |  |
| 19 | sphere | infinity | -322.8159 | mirror | flat mirror, drawn straight |
| 20 | even asphere | 160 | -20 | CaF2 |  |
| 21 | sphere | 1029.3354 | -39.7098 | air |  |
| 22 | sphere | 170 | -27 | CaF2 |  |
| 23 | sphere | 335.4155 | -25.7429 | air |  |
| 24 | sphere | 211.5661 | 25.7429 | mirror | concave mirror |
| 25 | sphere | 335.4155 | 27 | CaF2 |  |
| 26 | sphere | 170 | 39.7098 | air |  |
| 27 | sphere | 1029.3354 | 20 | CaF2 |  |
| 28 | even asphere | 160 | 322.8159 | air |  |
| 29 | sphere | infinity | -109.1661 | mirror | flat mirror, drawn straight |
| 30 | sphere | -2979.2971 | -27.9776 | CaF2 |  |
| 31 | sphere | 259.8472 | -1 | air |  |
| 32 | sphere | -274.0559 | -32.1994 | CaF2 |  |
| 33 | sphere | 788.0182 | -1 | air |  |
| 34 | sphere | -226.6395 | -40 | CaF2 |  |
| 35 | sphere | -775.7225 | -17.4073 | air |  |
| 36 | even asphere | 286.8379 | -18 | CaF2 |  |
| 37 | sphere | -220.3372 | -218.216 | air |  |
| 38 | even asphere | 800 | -25 | CaF2 |  |
| 39 | sphere | 369.0625 | -55.3479 | air |  |
| 40 | sphere | -246.436 | -31.1478 | CaF2 |  |
| 41 | even asphere | -707.1086 | -33.8357 | air |  |
| 42 | sphere | infinity | -5 | air | stop |
| 43 | sphere | -541.347 | -46.1825 | CaF2 |  |
| 44 | sphere | 339.2085 | -20.2043 | air |  |
| 45 | sphere | 186.8545 | -25 | CaF2 |  |
| 46 | sphere | 270.5486 | -1 | air |  |
| 47 | sphere | infinity | -27.9903 | CaF2 |  |
| 48 | sphere | 513.9686 | -1 | air |  |
| 49 | sphere | -361.1692 | -33.626 | CaF2 |  |
| 50 | sphere | 3025 | -1 | air |  |
| 51 | sphere | -154.7547 | -37.2001 | CaF2 |  |
| 52 | even asphere | -576.9675 | -1 | air |  |
| 53 | sphere | -139.4272 | -33.3665 | CaF2 |  |
| 54 | sphere | -736.4201 | -3.6217 | air |  |
| 55 | sphere | -1640.0282 | -32.3202 | CaF2 |  |
| 56 | sphere | infinity | -17 | air |  |
| 57 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5593067. A mirror sends the light back into the material
in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.00493E-08 | 5.77252E-13 | 1.82616E-18 | -4.73328E-22 | 5.51714E-27 | 5.08985E-32 |
| 8 | 0 | -2.0324E-07 | -2.35744E-12 | 2.48815E-15 | -3.92416E-20 | -3.37603E-23 | 3.13488E-27 |
| 18 | 0 | 1.02293E-08 | -3.1332E-14 | 7.13401E-18 | -1.6442E-21 | 3.02692E-25 | -2.1846E-29 |
| 20 | 0 | -1.78974E-08 | -3.14469E-13 | -1.08289E-17 | 1.61279E-22 | -3.64258E-26 | 2.91534E-30 |
| 28 | 0 | -1.78974E-08 | -3.14469E-13 | -1.08289E-17 | 1.61279E-22 | -3.64258E-26 | 2.91534E-30 |
| 36 | 0 | -2.10087E-08 | -4.273E-14 | 7.03324E-18 | -8.90549E-23 | -5.62876E-26 | 3.85251E-30 |
| 38 | 0 | 2.53912E-08 | 3.91063E-13 | 7.05067E-18 | 2.97494E-22 | -1.09989E-26 | 3.64199E-31 |
| 41 | 0 | -1.15678E-08 | -1.04478E-13 | -1.72165E-18 | 3.51511E-22 | -2.28722E-27 | 1.43968E-31 |
| 52 | 0 | -3.26364E-08 | -5.39112E-13 | 4.63415E-17 | -6.39744E-21 | 2.45549E-25 | -5.36486E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.84 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | -17 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C8 of surface 36 is printed as 7.03324e-48. 7.03324e-18 is used. Light from the
  edge of the field shows it: as printed the blur in the image is 3 micrometers there, with this
  value below 0.1 micrometer.
- The index of calcium fluoride (fluorite) is 1.5593067 at 157.6244 nm.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.84 at the image is printed. The one at the object is this times
  the magnification.
- Field: the radius of the image circle is printed. The field is a slit of 22 x 5 mm, 3 mm beside
  the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

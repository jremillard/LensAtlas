# Lithography lens with aspheric surfaces for 157 nm, NA 0.85

- lens: US6831731B2/example-3
- source: US6831731B2
- example: Working example 3, Table 3, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.85
- wavelength_um: 0.1576244
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. It has 22 lenses and no mirror, and all stand
on one straight axis. All lenses are of calcium fluoride. The patent turns the crystals of the
lenses against each other so that they do not split the light by its polarization.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.624 nm, the wavelength of the patent: CaF2 1.5593067.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 11.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1760.1477 | 13 | CaF2 |  |
| 2 | 154.1222 | 31.555 | air | asphere |
| 3 | -100.0051 | 35.1768 | CaF2 |  |
| 4 | -204.444 | 0.2632 | air |  |
| 5 | -229.9998 | 49.8862 | CaF2 | asphere |
| 6 | -205.2327 | 1 | air |  |
| 7 | -1022.41 | 43.9568 | CaF2 |  |
| 8 | -240.0184 | 1 | air |  |
| 9 | 305.3055 | 43.3393 | CaF2 |  |
| 10 | 13811.516 | 1 | air |  |
| 11 | 260.0366 | 49.9927 | CaF2 |  |
| 12 | 1061.5609 | 1.6965 | air |  |
| 13 | 201.2791 | 44.9989 | CaF2 |  |
| 14 | 1264.2864 | 1.0008 | air | asphere |
| 15 | 746.263 | 41.9997 | CaF2 |  |
| 16 | 554.5437 | 9.6189 | air |  |
| 17 | -1904.611 | 41.9988 | CaF2 |  |
| 18 | 100.884 | 66.1124 | air |  |
| 19 | -133.6471 | 13.1297 | CaF2 | asphere |
| 20 | 347.1443 | 81.4331 | air |  |
| 21 | -191.2608 | 47.9972 | CaF2 |  |
| 22 | 1567.7421 | 6.8417 | air | asphere |
| 23 | 2383.7446 | 45.8049 | CaF2 |  |
| 24 | -254.2886 | 1.0005 | air |  |
| 25 | -826.9931 | 27.1939 | CaF2 | asphere |
| 26 | -318.6391 | 1.0003 | air |  |
| 27 | 812.6131 | 58.9358 | CaF2 |  |
| 28 | -339.1799 | 3 | air |  |
| 29 | infinity | 35.7374 | air | stop |
| 30 | 1993.9339 | 60 | CaF2 |  |
| 31 | -299.7702 | 14.3166 | air |  |
| 32 | -250.3567 | 31.9046 | CaF2 |  |
| 33 | -409.2235 | 1 | air |  |
| 34 | -3543.395 | 36.4233 | CaF2 |  |
| 35 | -493.5664 | 1 | air |  |
| 36 | 326.4763 | 35.6384 | CaF2 |  |
| 37 | 2606.2523 | 1 | air |  |
| 38 | 150.1197 | 55 | CaF2 |  |
| 39 | 339.1014 | 6.399 | air | asphere |
| 40 | 213.3769 | 27.046 | CaF2 |  |
| 41 | 744.7389 | 4.27 | air |  |
| 42 | -17499.23 | 26.5 | CaF2 |  |
| 43 | infinity | 1.5001 | air |  |
| 44 | infinity | 26.5 | CaF2 |  |
| 45 | infinity | 8.0001 | air |  |

CaF2 is calcium fluoride with the index 1.5593067.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.27515E-07 | 9.94921E-12 | -4.927E-16 | 5.54636E-20 | 2.11035E-24 | 3.99019E-28 |
| 5 | 0 | -8.03956E-10 | 3.19003E-13 | 2.22399E-17 | 5.84971E-21 | -3.73576E-25 | 7.97949E-29 |
| 14 | 0 | 2.25598E-08 | -2.34895E-13 | 6.24176E-18 | 3.3346E-22 | -1.10294E-26 | 9.31768E-31 |
| 19 | 0 | 2.76204E-08 | 3.44284E-12 | 2.8845E-16 | 2.69641E-20 | 2.97751E-24 | 1.90637E-28 |
| 22 | 0 | 4.32103E-08 | -5.61223E-13 | -2.19658E-17 | 9.46389E-22 | 8.20013E-27 | -8.47779E-31 |
| 25 | 0 | -1.71489E-08 | 5.86948E-14 | -2.42163E-18 | 8.02913E-23 | -4.4579E-27 | 2.6431E-31 |
| 39 | 0 | -4.30405E-08 | 2.4769E-12 | -3.60186E-17 | -5.22555E-21 | 4.93476E-25 | -1.51028E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | 8.0001 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C12 of surface 2 is printed as -2.11035e-24. 2.11035e-24 is used. Light from
  the edge of the field shows it: as printed the blur in the image is 8 micrometers there, with this
  value below 0.05 micrometer.
- Correction: two aspheric terms are misprinted. The term C4 of surface 22 has the exponent e-8 and
  not e-9, and the term C12 of surface 39 is positive. Then the path difference is about 0.01
  wavelength instead of more than 3000.
- The index of calcium fluoride (fluorite) is 1.5593067 at 157.6244 nm.
- Aperture: the numerical aperture 0.85 at the image is printed. The one at the object is this times
  the magnification.
- Field: the radius of the image circle is printed. The field is a slit of 22 x 5 mm in the middle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

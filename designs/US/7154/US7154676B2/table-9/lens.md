# Lithography lens without mirrors for 193 nm, NA 0.95

- lens: US7154676B2/table-9
- source: US7154676B2
- example: Table 9, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.95
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a very high aperture
for a lens in air. It has 29 lenses and plates of quartz glass, and 13 surfaces are aspheric. The
beam is narrow at only one place, which keeps the lens short.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.56028895. The gas between the lenses
  has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 33.6 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.2375.
- Field: object heights up to 54.406.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | L710 |  |
| 2 | 6082.059008953 | 8 | SiO2 | asphere |
| 3 | 143.971066538 | 5.220564877 | HE193 |  |
| 4 | 220.728491318 | 14.894807261 | SiO2 | asphere |
| 5 | 255.425625405 | 25.437504335 | HE193 |  |
| 6 | -213.790257832 | 8.000767193 | SiO2 |  |
| 7 | 363.835685805 | 7.715328993 | HE193 | asphere |
| 8 | 609.577684342 | 43.91394313 | SiO2 |  |
| 9 | -315.746821165 | 0.872144807 | HE193 |  |
| 10 | 455.762005384 | 27.106087992 | SiO2 | asphere |
| 11 | 7229.021339243 | 0.704758668 | HE193 |  |
| 12 | 251.626671247 | 20.976022785 | SiO2 |  |
| 13 | 363.067076891 | 3.470948804 | HE193 |  |
| 14 | 282.856636492 | 67.559653556 | SiO2 |  |
| 15 | -901.244370913 | 2.358079827 | HE193 |  |
| 16 | 160.340001669 | 41.15579924 | SiO2 |  |
| 17 | 490.332334286 | 1.78700686 | HE193 |  |
| 18 | 400.692503878 | 17.482624917 | SiO2 |  |
| 19 | 1050.089846531 | 1.273289975 | HE193 |  |
| 20 | 682.408004442 | 43.747762196 | SiO2 |  |
| 21 | 3103.10264066 | 10.767552226 | HE193 |  |
| 22 | -449.343998255 | 8.151994354 | SiO2 |  |
| 23 | 481.606355829 | 34.23619783 | HE193 | asphere |
| 24 | -121.665966102 | 8.4 | SiO2 |  |
| 25 | 374.980814433 | 26.204024332 | HE193 |  |
| 26 | -143.249767685 | 8.035536657 | SiO2 |  |
| 27 | 884.703729247 | 23.779221943 | HE193 |  |
| 28 | -243.493696219 | 18.114116074 | SiO2 |  |
| 29 | 11014.244256721 | 14.108602625 | HE193 |  |
| 30 | -1710.670778965 | 36.476108265 | SiO2 |  |
| 31 | -509.290793668 | 3.799046038 | HE193 | asphere |
| 32 | -522.760271037 | 55.102056532 | SiO2 |  |
| 33 | -162.101214724 | 0.7 | HE193 |  |
| 34 | 408.832035177 | 12 | SiO2 |  |
| 35 | 285.314514094 | 38.599460894 | HE193 |  |
| 36 | 1647.197381937 | 12 | SiO2 | asphere |
| 37 | 452.111295331 | 11.431144357 | HE193 |  |
| 38 | 495.143365449 | 50.265656014 | SiO2 |  |
| 39 | -1181.45121824 | 0.7 | HE193 |  |
| 40 | 504.444538837 | 108.30373963 | SiO2 |  |
| 41 | -402.4069096 | 35.218931962 | HE193 | asphere |
| 42 | -260.687700983 | 15.75 | SiO2 |  |
| 43 | -501.804439493 | 67 | HE193 | asphere |
| 44 | infinity | -40 | HE193 | diaphragm |
| 45 | 439.02392191 | 15.75 | SiO2 | asphere |
| 46 | 286.281672961 | 18.419961595 | HE193 |  |
| 47 | 320.64078354 | 98.196888764 | SiO2 |  |
| 48 | -938.097514827 | 0.7 | HE193 | asphere |
| 49 | 302.624264758 | 84.6188765 | SiO2 |  |
| 50 | -3200.587702255 | 0.730670643 | HE193 | asphere |
| 51 | 170.842340056 | 38.31774938 | SiO2 |  |
| 52 | 222.792535873 | 1.14435772 | HE193 |  |
| 53 | 170.961511698 | 59.82536641 | SiO2 |  |
| 54 | 671.886005497 | 14.14474884 | HE193 | asphere |
| 55 | -1782.275044587 | 16.050043219 | SiO2 |  |
| 56 | 683.979935539 | 3.683343415 | HE193 |  |
| 57 | 415.132395267 | 20.066273975 | SiO2 |  |
| 58 | -3089.397426921 | 2.7 | L710 |  |
| 59 | infinity | 3.15 | SiO2 |  |
| 60 | infinity | 9 | L710 |  |

SiO2 is fused silica with the index 1.56028895. L710 is air with the index 0.999982. HE193 is helium
with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.13378195E-08 | -1.21093962E-12 | 4.03974995E-15 | -9.55444255E-19 | 1.47785598E-22 | -1.63598785E-26 | 8.81916303E-31 |
| 4 | 0 | 2.40106346E-07 | -1.01253531E-11 | -3.29559355E-15 | 7.33617239E-19 | -8.72083684E-23 | 6.00312066E-27 | -1.80286882E-31 |
| 7 | 0 | 4.1800937E-08 | -2.90287476E-12 | -6.63126937E-17 | -1.02006062E-20 | 1.19401776E-24 | -3.86272749E-29 | 1.07942556E-33 |
| 10 | 0 | 1.02570958E-08 | 1.91710967E-13 | -2.01472753E-17 | -9.85838048E-22 | 8.93935503E-26 | -2.25592871E-30 | 6.58672348E-36 |
| 23 | 0 | 1.54526224E-07 | 5.83194952E-12 | 3.45258425E-16 | 3.91617672E-20 | 4.12332466E-25 | 3.60449958E-28 | 5.30220523E-32 |
| 31 | 0 | 1.9672268E-08 | -5.3145603E-13 | -2.13215304E-17 | 7.6969783E-22 | 2.76794296E-27 | -3.72884626E-31 | 5.44983867E-37 |
| 36 | 0 | 1.62423735E-09 | -2.90322074E-14 | -1.28032707E-18 | -8.13073474E-24 | -2.82547328E-28 | -1.12054203E-32 | 3.63330556E-37 |
| 41 | 0 | -8.25877332E-10 | -1.35293772E-14 | -1.52207044E-19 | -3.79513424E-24 | 4.7019428E-29 | 1.38778762E-33 | 2.29251252E-38 |
| 43 | 0 | -7.5568588E-10 | 3.51491917E-15 | -1.00447098E-19 | -2.72274784E-24 | 7.10036568E-29 | 2.88999682E-33 | -6.70709105E-38 |
| 45 | 0 | -3.91274835E-09 | -3.25534545E-15 | 9.56631278E-19 | -3.12533946E-24 | 1.64402231E-28 | 3.02878298E-33 | -6.01532104E-38 |
| 48 | 0 | -5.54279925E-10 | 4.37404892E-14 | -2.36005962E-20 | 5.02991088E-24 | 1.62614899E-28 | -6.64121367E-34 | 1.69853177E-38 |
| 50 | 0 | 9.18566931E-10 | 2.34181695E-14 | -2.3771898E-19 | -4.99822008E-24 | 4.49770758E-29 | 1.89095883E-33 | -3.256787E-38 |
| 54 | 0 | 4.98993424E-10 | 2.96497812E-14 | 7.13814561E-19 | 6.37411566E-23 | -9.87253699E-27 | 8.78681835E-31 | -3.08278753E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.95 |  | 0.0095 | printed | text |
| image | paraxial image behind the last surface of the table |  | 9 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C7 (A16) of surface 4 is printed as -1.30286882e-31. -1.80286882e-31 is used.
  Light from the edge of the field shows it: as printed the blur in the image is 13 micrometers
  there, with this value 0.6 micrometer.
- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The whole length from reticle to wafer is 1321.62 mm.
- Aperture: the numerical aperture 0.95 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed half diameter of the object plane.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

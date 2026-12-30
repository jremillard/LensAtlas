# Lithography lens for 193 nm, NA 0.75, one aspheric surface

- lens: US6954316B2/table-2
- source: US6954316B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193304
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 30 lenses and a flat plate in front of the wafer, of quartz glass and
2 of calcium fluoride. The one aspheric surface sits in the first narrow place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.560289 and CaF2 1.501436. The gas
  between the lenses has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.9993 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14.5311 | L710 |  |
| 2 | -168.0171 | 7 | SiO2 |  |
| 3 | 494.67225 | 7.8655 | HE193 |  |
| 4 | 2470.60478 | 17.5906 | SiO2 |  |
| 5 | -238.16599 | 0.7 | HE193 |  |
| 6 | 1299.55339 | 17.5821 | SiO2 |  |
| 7 | -301.66419 | 0.7 | HE193 |  |
| 8 | 481.31484 | 18.6248 | SiO2 |  |
| 9 | -473.57399 | 0.7 | HE193 |  |
| 10 | 266.88043 | 21.7634 | SiO2 |  |
| 11 | -708.35185 | 0.7 | HE193 |  |
| 12 | 214.11073 | 26.1927 | SiO2 |  |
| 13 | 100.96743 | 23.5803 | HE193 |  |
| 14 | -1862.02312 | 6.3 | SiO2 |  |
| 15 | 134.04061 | 23.1274 | HE193 |  |
| 16 | -258.8671 | 6.3 | SiO2 |  |
| 17 | 209.11797 | 4.1357 | HE193 |  |
| 18 | 260.76414 | 10 | SiO2 |  |
| 19 | 306.31791 | 26.7167 | HE193 |  |
| 20 | -150.53952 | 8 | SiO2 |  |
| 21 | -343.08973 | 12.2234 | HE193 | asphere |
| 22 | -255.62602 | 14.5522 | CaF2 |  |
| 23 | -155.60089 | 0.7135 | HE193 |  |
| 24 | 2570.44473 | 36.4559 | SiO2 |  |
| 25 | -197.3411 | 0.7 | HE193 |  |
| 26 | 658.21211 | 37.533 | SiO2 |  |
| 27 | -304.78835 | 12.5228 | HE193 |  |
| 28 | 165.31624 | 40.9031 | SiO2 |  |
| 29 | -4380.57486 | 4.7796 | HE193 |  |
| 30 | 229.18415 | 15 | SiO2 |  |
| 31 | 127.94022 | 29.9427 | HE193 |  |
| 32 | -406.54392 | 6.3 | SiO2 |  |
| 33 | 319.24233 | 21.1149 | HE193 |  |
| 34 | -194.65176 | 6.3 | SiO2 |  |
| 35 | 181.88877 | 36.3561 | HE193 |  |
| 36 | -117.18877 | 6.3 | SiO2 |  |
| 37 | 1557.90278 | 19.4997 | HE193 |  |
| 38 | -219.93598 | 13.5189 | SiO2 |  |
| 39 | -188.67644 | 0.7 | HE193 |  |
| 40 | -1338.43234 | 33.3397 | SiO2 |  |
| 41 | -203.66807 | 0.7 | HE193 |  |
| 42 | 940.74664 | 37.9766 | SiO2 |  |
| 43 | -328.34415 | 7.0063 | HE193 |  |
| 44 | infinity | 0 | HE193 | diaphragm |
| 45 | 852.93737 | 33.9995 | SiO2 |  |
| 46 | -429.06783 | 0.7 | HE193 |  |
| 47 | 293.26753 | 39.6485 | SiO2 |  |
| 48 | -1122.40839 | 25.1587 | HE193 |  |
| 49 | -250.45086 | 12 | SiO2 |  |
| 50 | -2403.16353 | 15.7564 | HE193 |  |
| 51 | -418.77311 | 35.6541 | SiO2 |  |
| 52 | -229.5138 | 0.7 | HE193 |  |
| 53 | 157.59158 | 29.5131 | SiO2 |  |
| 54 | 411.55925 | 0.7 | HE193 |  |
| 55 | 135.23398 | 26.6934 | SiO2 |  |
| 56 | 312.28548 | 12.0796 | HE193 |  |
| 57 | 1974.55831 | 12 | SiO2 |  |
| 58 | 304.24095 | 0.7 | HE193 |  |
| 59 | 135.28036 | 33.4905 | SiO2 |  |
| 60 | 56.37313 | 1.2983 | HE193 |  |
| 61 | 53.46309 | 33.2706 | CaF2 |  |
| 62 | 351.0741 | 3.0893 | HE193 |  |
| 63 | infinity | 3 | SiO2 |  |
| 64 | infinity | 12 | L710 |  |

SiO2 is fused silica with the index 1.560289; CaF2 is calcium fluoride with the index 1.501436. L710
is air with the index 0.999982. HE193 is helium with the index 0.999712.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 21 | 10.137327 | 4.0139591E-08 | 1.1813452E-13 | 4.5259406E-17 | -2.9594696E-21 | 1.1174027E-24 | -6.2923814E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the diaphragm.
- The whole length from mask to wafer is 1000 mm, as printed.
- Correction: the radius of surface 38 is printed as 219.93598, without a minus sign. The sister
  lens of Table 1 has -217.57963 there, and only the negative value gives the printed reduction and
  image.
- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 32 mm gives the printed length.
- The printed constants of the aspheric surface have signs that differ between the tables. Those of
  Table 3, which belong to the same surface, are used; the trace proves them.
- The table has a plane and the diaphragm in front of the same lens. The plane is joined with the
  distance to the diaphragm.
- The reduction of four follows from the table.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed half diameter of the image, 14.020 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

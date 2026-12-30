# Lithography lens for 193 nm, NA 0.75, one aspheric surface

- lens: US6954316B2/table-1
- source: US6954316B2
- example: Table 1, FIG. 2, in text.md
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
one of calcium fluoride. The one aspheric surface sits in the first narrow place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 193.304 nm, the wavelength of the patent: SiO2 1.560289 and CaF2 1.501436. The gas
  between the lenses has an index of its own in the table: L710 0.999982, HE193 0.999712.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 31.9999 from surface 1, in a medium L710.
- Stop: surface 44.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14.6448 | L710 |  |
| 2 | -166.55059 | 7 | SiO2 |  |
| 3 | 506.05751 | 7.6109 | HE193 |  |
| 4 | 2154.09731 | 17.8345 | SiO2 |  |
| 5 | -236.44399 | 0.7 | HE193 |  |
| 6 | 1300.07069 | 17.5997 | SiO2 |  |
| 7 | -300.86909 | 0.7 | HE193 |  |
| 8 | 485.10529 | 18.6566 | SiO2 |  |
| 9 | -465.03408 | 0.7 | HE193 |  |
| 10 | 269.9323 | 21.2497 | SiO2 |  |
| 11 | -759.19722 | 0.7 | HE193 |  |
| 12 | 210.59503 | 26.0777 | SiO2 |  |
| 13 | 100.59316 | 23.6901 | HE193 |  |
| 14 | -1723.36549 | 6.3 | SiO2 |  |
| 15 | 134.93156 | 23.1342 | HE193 |  |
| 16 | -253.77701 | 6.3 | SiO2 |  |
| 17 | 207.65329 | 3.7881 | HE193 |  |
| 18 | 248.43656 | 10 | SiO2 |  |
| 19 | 289.02332 | 27.2836 | HE193 |  |
| 20 | -149.66622 | 8 | SiO2 |  |
| 21 | -343.08973 | 12.267 | HE193 | asphere |
| 22 | -261.71401 | 14.0893 | SiO2 |  |
| 23 | -158.93251 | 0.7056 | HE193 |  |
| 24 | 2089.67024 | 36.8436 | SiO2 |  |
| 25 | -197.66453 | 0.7 | HE193 |  |
| 26 | 656.07716 | 36.9267 | SiO2 |  |
| 27 | -310.68503 | 15.0566 | HE193 |  |
| 28 | 163.06222 | 40.6761 | SiO2 |  |
| 29 | -4111.47456 | 3.5361 | HE193 |  |
| 30 | 250.51145 | 15 | SiO2 |  |
| 31 | 127.80623 | 29.9608 | HE193 |  |
| 32 | -395.01305 | 6.3 | SiO2 |  |
| 33 | 365.1079 | 20.3664 | HE193 |  |
| 34 | -193.49584 | 6.3 | SiO2 |  |
| 35 | 181.51555 | 36.3017 | HE193 |  |
| 36 | -117.90431 | 6.3037 | SiO2 |  |
| 37 | 1509.29994 | 19.7322 | HE193 |  |
| 38 | -217.57963 | 13.5438 | SiO2 |  |
| 39 | -187.32781 | 0.7 | HE193 |  |
| 40 | -1458.10055 | 33.4944 | SiO2 |  |
| 41 | -205.38045 | 0.7 | HE193 |  |
| 42 | 975.11627 | 38.4016 | SiO2 |  |
| 43 | -328.97948 | 6.858 | HE193 |  |
| 44 | infinity | 0 | HE193 | diaphragm |
| 45 | 862.1524 | 33.9785 | SiO2 |  |
| 46 | -429.49378 | 0.7 | HE193 |  |
| 47 | 290.91831 | 39.9124 | SiO2 |  |
| 48 | -1135.09587 | 25.2506 | HE193 |  |
| 49 | -250.90293 | 12 | SiO2 |  |
| 50 | -2698.09888 | 15.7215 | HE193 |  |
| 51 | -428.51713 | 35.3166 | SiO2 |  |
| 52 | -229.75028 | 0.7 | HE193 |  |
| 53 | 157.14389 | 29.4847 | SiO2 |  |
| 54 | 407.42757 | 0.7 | HE193 |  |
| 55 | 135.439 | 26.6103 | SiO2 |  |
| 56 | 312.12527 | 12.0496 | HE193 |  |
| 57 | 1941.44476 | 12 | SiO2 |  |
| 58 | 299.45406 | 0.7 | HE193 |  |
| 59 | 134.94509 | 33.4425 | SiO2 |  |
| 60 | 56.32593 | 1.3033 | HE193 |  |
| 61 | 53.43496 | 33.3158 | CaF2 |  |
| 62 | 353.20173 | 3.0808 | HE193 |  |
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
- Correction: the distance behind surface 55 is printed as 28.6103. The sister lens of Table 2 has
  26.6934 there. With 26.6103 the lens has the printed length, and the path difference on the axis
  falls from 5 waves to 0.01, so this value is used.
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

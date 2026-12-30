# Lithography lens for 157 nm, NA 0.82, table 1

- lens: US6556353B2/table-1
- source: US6556353B2
- example: Tables 1 and 2, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.82
- wavelength_um: 0.15762
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Projection optical system, projection exposure apparatus, and projection exposure method". Lenses
of calcium fluoride and barium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.0027 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.205.
- Field: image heights up to 10.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -651.4672 | 13 | 1.5593067 |  |
| 2 | 196.7214404731 | 21.6151 | air | asphere |
| 3 | -110 | 49.9993 | 1.5593067 |  |
| 4 | -2500 | 1 | air |  |
| 5 | -184501.8450184502 | 46.9803 | 1.5593067 | asphere |
| 6 | -201.4467 | 1 | air |  |
| 7 | -1922.8315 | 30.6714 | 1.5593067 |  |
| 8 | -271.1975 | 1 | air |  |
| 9 | 508.9911 | 36.4902 | 1.5593067 |  |
| 10 | -574.2044 | 55.7956 | air |  |
| 11 | 895.2837 | 32.4709 | 1.5593067 |  |
| 12 | -458.1257 | 1 | air |  |
| 13 | 266.6754 | 46.8959 | 1.5593067 |  |
| 14 | 915.2035 | 1 | air |  |
| 15 | 175.9242 | 49.9504 | 1.5593067 |  |
| 16 | 138.1599035091 | 15.4504 | air | asphere |
| 17 | infinity | 13 | 1.65669 |  |
| 18 | 124.7711 | 28.1255 | air |  |
| 19 | -117.9102 | 50 | 1.5593067 |  |
| 20 | -200 | 5.6946 | air | asphere |
| 21 | -146.757 | 30 | 1.65669 |  |
| 22 | 1067.4538 | 39.0891 | air |  |
| 23 | -229.346 | 50 | 1.65669 |  |
| 24 | 1008.2204 | 4.0037 | air |  |
| 25 | 972.025117129 | 47.4643 | 1.5593067 | asphere |
| 26 | -206.0879 | 10.0572 | air |  |
| 27 | 1092.637 | 53.2867 | 1.5593067 |  |
| 28 | -218.2017 | 1 | air |  |
| 29 | -467.9204 | 20 | 1.65669 |  |
| 30 | 346.0346 | 1 | air |  |
| 31 | 273.4143 | 44.1478 | 1.5593067 |  |
| 32 | -1673.6551 | 1 | air |  |
| 33 | 309.1394 | 51.7187 | 1.5593067 |  |
| 34 | -450.9566 | 8.2655 | air |  |
| 35 | -314.0034 | 20 | 1.65669 |  |
| 36 | 2022.0764 | 13.2775 | air |  |
| 37 | infinity | 23.3438 | air | stop |
| 38 | -488.5262 | 20.2571 | 1.65669 |  |
| 39 | 335.5696 | 1 | air |  |
| 40 | 330.4692 | 41.7072 | 1.5593067 |  |
| 41 | -821.3865 | 1 | air |  |
| 42 | 250 | 41.9068 | 1.5593067 |  |
| 43 | 1080.8488 | 23.7787 | air |  |
| 44 | 192.507 | 40 | 1.5593067 |  |
| 45 | 615.8599 | 1 | air |  |
| 46 | 169.4237 | 49.8065 | 1.5593067 |  |
| 47 | 698.2362552193 | 1 | air | asphere |
| 48 | 108.6565 | 43.9455 | 1.5593067 |  |
| 49 | 237.8455003199 | 7.8016 | air | asphere |
| 50 | -2721.0405 | 50 | 1.5593067 |  |
| 51 | infinity | 9 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.2838E-07 | 1.47277E-11 | -1.30058E-15 | 1.28064E-19 | -7.3917E-24 | 0 |
| 5 | 0 | -5.49861E-08 | 2.09715E-12 | -1.20561E-16 | 5.79847E-21 | -2.02391E-25 | 0 |
| 16 | 0 | -5.64051E-08 | -4.2814E-12 | -1.91521E-16 | -5.03997E-21 | -2.06507E-25 | 0 |
| 20 | 0 | -7.90936E-09 | 2.9322E-12 | -3.42737E-16 | -1.82036E-20 | -1.51282E-24 | 0 |
| 25 | 0 | -4.38752E-08 | 1.0689E-12 | -5.19567E-17 | 1.67942E-21 | -4.80066E-26 | 0 |
| 47 | 0 | 4.21052E-08 | -2.68961E-13 | 4.25981E-17 | -9.44829E-22 | 9.58713E-26 | 0 |
| 49 | 0 | -2.60476E-08 | -2.45839E-12 | -9.81701E-16 | 4.09695E-21 | 3.33675E-24 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.82. The one at the object is
  calculated with the magnification.
- Index: printed in the text, 1.5593067 for calcium fluoride and 1.65669 for barium fluoride at
  157.62 nm.
- Field: the round image field has a diameter of 20.6 mm.
- Aspheres: the curvatures at the axis and the terms are in table 2.
- With NA 0.82 the path difference on the axis is below 0.01 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

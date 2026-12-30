# Immersion lithography lens of one glass, 193 nm, 8:1, NA 1.35

- lens: US7187503B2/table-6
- source: US7187503B2
- example: Tables 6 and 7, Fig. 4 in text.md
- type: lithography, lenses
- elements: 42
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.125
- numerical_aperture: 1.35
- wavelength_um: 0.193368
- reading: AI

## Description

A lens by Carl Zeiss SMT for printing the finest structures of computer chips, from the patent
"Refractive projection objective for immersion lithography". It has only lenses, no mirrors, all of
fused silica, in five groups with one waist. A liquid fills the space between the last lens and the
wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193.368 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 29.959527308 from surface 1.
- Stop: surface 38.
- Aperture: numerical aperture 1.35. It is printed for the side of the image.
- Field: object heights up to 56.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.016913454 | air |  |
| 2 | -1424.443154673 | 9.987985063 | 1.56078570 | asphere |
| 3 | 531.050343653 | 9.225587631 | 1.00003289 |  |
| 4 | -1315.866097532 | 9.986132305 | 1.56078570 |  |
| 5 | 143.128482593 | 40.559989076 | 1.00003289 | asphere |
| 6 | 641.32104315 | 49.240502472 | 1.56078570 | asphere |
| 7 | -218.977712869 | 0.998798945 | 1.00003289 |  |
| 8 | -1092.677562181 | 19.902882081 | 1.56078570 |  |
| 9 | -311.840626623 | 0.998466971 | 1.00003289 |  |
| 10 | 231.49547926 | 9.997963953 | 1.56078570 |  |
| 11 | 136.424871433 | 14.583455774 | 1.00003289 | asphere |
| 12 | 207.612238848 | 41.794232842 | 1.56078570 |  |
| 13 | -342.405731396 | 0.999019752 | 1.00003289 |  |
| 14 | 88.460595521 | 57.657980357 | 1.56078570 |  |
| 15 | 95.574785628 | 11.929831887 | 1.00003289 |  |
| 16 | 143.800783044 | 9.99891289 | 1.56078570 |  |
| 17 | 54.871822384 | 37.580075846 | 1.00003289 |  |
| 18 | -91.160542057 | 26.385017659 | 1.56078570 |  |
| 19 | 145.971856718 | 33.207912138 | 1.00003289 | asphere |
| 20 | -63.479146081 | 10.065790428 | 1.56078570 |  |
| 21 | 566.741654029 | 18.182386924 | 1.00003289 |  |
| 22 | -295.688670061 | 40.326191169 | 1.56078570 |  |
| 23 | -137.87937682 | 1.058510991 | 1.00003289 |  |
| 24 | -234.46140151 | 32.298714405 | 1.56078570 |  |
| 25 | -155.870582526 | 2.467573485 | 1.00003289 |  |
| 26 | -457.573287328 | 34.513989921 | 1.56078570 | asphere |
| 27 | -256.328309848 | 0.999233259 | 1.00003289 |  |
| 28 | -7362.805157612 | 33.881595936 | 1.56078570 |  |
| 29 | -433.193106668 | 0.999119988 | 1.00003289 |  |
| 30 | 733.950029037 | 33.171028525 | 1.56078570 |  |
| 31 | -797.700668581 | 0.999523145 | 1.00003289 | asphere |
| 32 | 628.671569204 | 54.808414933 | 1.56078570 |  |
| 33 | -421.327827135 | 40.550671041 | 1.00003289 |  |
| 34 | -183.041534671 | 14.245361502 | 1.56078570 | asphere |
| 35 | -590.419446395 | 0.999852843 | 1.00003289 |  |
| 36 | 420.004155385 | 46.911699389 | 1.56078570 |  |
| 37 | -1311.368773664 | 30.643333522 | 1.00003289 | asphere |
| 38 | infinity | -29.650615857 | 1.00003289 | plane of the diaphragm |
| 39 | 302.808388697 | 60.633906849 | 1.56078570 |  |
| 40 | -1328.310374037 | 0.99771423 | 1.00003289 | asphere |
| 41 | 124.075249887 | 53.974430752 | 1.56078570 |  |
| 42 | 598.110457937 | 0.995860546 | 1.00003289 | asphere |
| 43 | 59.889952115 | 60.10936654 | 1.56078570 |  |
| 44 | infinity | 1.000052369 | 1.43662694 | immersion liquid |

Materials are given by index: fused silica, purge gas (helium) and the immersion liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.2682192E-07 | -4.48881873E-11 | 2.12450788E-15 | 8.08450652E-19 | -3.44540449E-22 | 4.1020986E-26 |
| 5 | 0 | -3.11728384E-07 | 2.80630147E-12 | 1.91939883E-15 | -8.18512919E-19 | 1.505847E-22 | -8.32448975E-27 |
| 6 | 0 | -1.40214999E-07 | 1.58684255E-11 | -8.63321874E-16 | -3.40279126E-20 | 1.56369475E-23 | -9.12764213E-28 |
| 11 | 0 | -4.72454704E-08 | 3.4641648E-12 | -1.09160042E-16 | -9.56055803E-21 | 1.67190428E-24 | -7.0852566E-29 |
| 19 | 0 | -2.76571892E-07 | -1.8564384E-11 | -1.36453442E-15 | 3.50300729E-19 | -1.87275583E-22 | 5.25847463E-26 |
| 26 | 0 | 4.80486857E-09 | 8.75328485E-13 | -1.21918811E-17 | 1.75313663E-22 | -1.92362253E-26 | 9.56346186E-31 |
| 31 | 0 | 1.19764229E-08 | 1.91699881E-13 | -7.05272499E-18 | 1.33971804E-22 | -4.92635133E-27 | 6.37372485E-32 |
| 34 | 0 | 1.71472327E-08 | 4.46253272E-14 | 5.49240286E-18 | -2.26404865E-22 | 1.06225351E-26 | 2.307214E-31 |
| 37 | 0 | -2.25392291E-09 | 8.74411421E-13 | -4.6112867E-17 | 9.65794382E-22 | 4.8587768E-27 | -2.79511512E-31 |
| 40 | 0 | -1.45855175E-08 | 5.45064648E-14 | 5.13932305E-17 | -3.50786399E-21 | 9.44625063E-26 | -9.23548061E-31 |
| 42 | 0 | 4.95488619E-08 | -1.77810485E-12 | 1.3863405E-16 | -2.17059559E-21 | 1.34695165E-25 | -9.49441E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -0.125 |  | 0.0002 | printed | text |
| bf | paraxial image distance from the last surface |  | 1.000052369 | mm | 0.004 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the wafer is 1.35 by the text.
- The light on the axis meets within a tenth of a wave at full aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.35 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification -0.125), and the patent gives
  the numerical aperture where the picture is.

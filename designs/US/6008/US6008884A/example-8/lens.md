# US6008884A, example 8: lens for printing chips with ultraviolet light, NA 0.8

- lens: US6008884A/example-8
- source: US6008884A
- example: Working example 8, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.8
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 29 lenses are of fused silica
and 3 surfaces are aspheric. The numerical aperture on the wafer is 0.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 92 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.2.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 718.85125 | 20 | 1.50839 |  |
| 2 | 419.7627 | 10 | air |  |
| 3 | 37714.38709 | 22.138562 | 1.50839 |  |
| 4 | -310.652 | 0.1 | air |  |
| 5 | 350.5668 | 25.585801 | 1.50839 |  |
| 6 | -839.94573 | 0.1 | air |  |
| 7 | 187.27742 | 15 | 1.50839 |  |
| 8 | 129.63561 | 10.193899 | air |  |
| 9 | 185.52772 | 37.726567 | 1.50839 |  |
| 10 | -359.67498 | 10 | air |  |
| 11 | -380.9284 | 10.032688 | 1.50839 |  |
| 12 | 117.09613 | 32.010931 | air |  |
| 13 | -287.9355 | 10 | 1.50839 |  |
| 14 | 194.76378 | 32.284079 | air | asphere |
| 15 | -158.72745 | 10.003793 | 1.50839 |  |
| 16 | -1178.65823 | 36.540933 | air |  |
| 17 | -123.26109 | 29.351802 | 1.50839 |  |
| 18 | -133.12159 | 1 | air |  |
| 19 | -502.15858 | 25 | 1.50839 |  |
| 20 | -302.23345 | 0.1 | air |  |
| 21 | 7363.85681 | 43.843308 | 1.50839 |  |
| 22 | -425.68991 | 0.1 | air |  |
| 23 | 1729.87203 | 45.555947 | 1.50839 |  |
| 24 | -600 | 0.2 | air |  |
| 25 | 865.80263 | 40.012505 | 1.50839 |  |
| 26 | -1554.86289 | 2.156975 | air |  |
| 27 | 509.3991 | 43.360383 | 1.50839 |  |
| 28 | 99999 | 3.749801 | air |  |
| 29 | 378.69505 | 44.864067 | 1.50839 |  |
| 30 | 3000 | 1e-06 | air |  |
| 31 | 308.96606 | 53.780418 | 1.50839 |  |
| 32 | 506.87544 | 5 | air |  |
| 33 | 802.31214 | 13.80146 | 1.50839 |  |
| 34 | 146.2175 | 72.358454 | air | asphere |
| 35 | -229.01266 | 15 | 1.50839 |  |
| 36 | 241.96265 | 73.3895 | air |  |
| 37 | -309.06925 | 10 | 1.50839 | asphere |
| 38 | 551.94211 | 6.102207 | air |  |
| 39 | 752.97283 | 45.58118 | 1.50839 |  |
| 40 | -416.05599 | 15 | air |  |
| 41 | infinity | 15 | air | stop |
| 42 | -4226.71251 | 38.697035 | 1.50839 |  |
| 43 | -420.4123 | 0.1 | air |  |
| 44 | 546.12722 | 57.018027 | 1.50839 |  |
| 45 | -752.79962 | 36.208246 | air |  |
| 46 | -292.99042 | 25 | 1.50839 |  |
| 47 | -526.52023 | 4.113016 | air |  |
| 48 | 1204.71132 | 54.11843 | 1.50839 |  |
| 49 | -639.03474 | 0.1 | air |  |
| 50 | 556.47285 | 50.363514 | 1.50839 |  |
| 51 | -1972.93848 | 0.1 | air |  |
| 52 | 244.15849 | 53.094475 | 1.50839 |  |
| 53 | 700 | 0.1 | air |  |
| 54 | 192.23824 | 49.559672 | 1.50839 |  |
| 55 | 568.53429 | 14.794053 | air |  |
| 56 | 99999 | 30.75487 | 1.50839 |  |
| 57 | 307.32702 | 11.5539 | air |  |
| 58 | 186.45334 | 68.5595 | 1.50839 |  |
| 59 | 1043.9861 | 27.74 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 14 | 0 | -8.25926E-08 | -2.20422E-12 | -4.47231E-17 | -1.46561E-20 | 1.84702E-24 | -2.87752E-28 |
| 34 | 0 | -5.02044E-09 | -2.64019E-13 | -9.64365E-18 | -1.33885E-24 | -3.03209E-26 | 9.72304E-31 |
| 37 | 0 | 2.95553E-09 | 1.82366E-13 | 6.50083E-18 | 3.76932E-22 | -2.40887E-27 | 8.49451E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 27.74 | mm | 0.15 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the thickness of surface 57 is printed as 11.653900. With 11.553900 the length from
  object to image is the printed 1500.0 mm instead of 1500.1, and the light on the axis meets within
  0.0004 mm. Example 9 has 11.553900 in the same place.
- Misprint: the aspheric surfaces are printed as S14, S35 and S40. With the terms of S35 on surface
  34 and those of S40 on surface 37 the light on the axis meets within 0.0004 mm; on the printed
  surfaces it spreads over 13 mm. The other examples also have an aspheric surface 34.
- Length from object to image: printed 1500 mm, sum of the table 1500.000 mm.
- The patent prints the numerical aperture at the image, 0.8. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.

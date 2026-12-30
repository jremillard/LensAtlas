# Lithography lens for 351 nm, NA 0.7, one aspheric surface

- lens: US6954316B2/table-4
- source: US6954316B2
- example: Table 4, FIG. 4, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere, even asphere
- materials: FK5, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
- wavelength_um: 0.3511
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 30 lenses and a flat plate in front of the wafer, all of the crown
glass FK5, for an excimer laser at 351 nm. The one aspheric surface sits in the first narrow place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 351.1 nm, the wavelength of the patent: FK5 1.506235. The gas between the lenses has
  an index of its own in the table: L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35.024 from surface 1, in a medium L710.
- Stop: surface 43.
- Numerical aperture at the object 0.175.
- Field: image heights up to 14.02.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -908.93348 | 7 | FK5 |  |
| 2 | 284.3255 | 6.4165 | L710 |  |
| 3 | 968.84099 | 23.7611 | FK5 |  |
| 4 | -212.21935 | 0.7 | L710 |  |
| 5 | 413.73094 | 17.2081 | FK5 |  |
| 6 | -424.88479 | 18.8724 | L710 |  |
| 7 | 591.81336 | 19.7102 | FK5 |  |
| 8 | -250.67222 | 0.7 | L710 |  |
| 9 | -2772.23751 | 12.8582 | FK5 |  |
| 10 | -255.60433 | 0.7 | L710 |  |
| 11 | 4699.63023 | 9.0382 | FK5 |  |
| 12 | 120.65688 | 26.0302 | L710 |  |
| 13 | -182.28783 | 6 | FK5 |  |
| 14 | 302.39827 | 20.1533 | L710 |  |
| 15 | -140.55154 | 6 | FK5 |  |
| 16 | 205.78996 | 0.7 | L710 |  |
| 17 | 197.09815 | 10 | FK5 |  |
| 18 | 223.79756 | 27.0961 | L710 |  |
| 19 | -191.72586 | 8 | FK5 |  |
| 20 | -343.08973 | 2.2458 | L710 | asphere |
| 21 | -292.95078 | 19.3593 | FK5 |  |
| 22 | -143.32621 | 0.7 | L710 |  |
| 23 | 1440.49435 | 47.0689 | FK5 |  |
| 24 | -155.30867 | 0.7 | L710 |  |
| 25 | -2647.76343 | 13.832 | FK5 |  |
| 26 | -483.82832 | 0.7 | L710 |  |
| 27 | 169.6276 | 45.9417 | FK5 |  |
| 28 | -1090.68864 | 3.2649 | L710 |  |
| 29 | 102.0779 | 10 | FK5 |  |
| 30 | 100.3816 | 40.1873 | L710 |  |
| 31 | -504.79995 | 6 | FK5 |  |
| 32 | 130.61081 | 34.6867 | L710 |  |
| 33 | -153.51955 | 6 | FK5 |  |
| 34 | 284.44035 | 34.2788 | L710 |  |
| 35 | -114.12583 | 8.2925 | FK5 |  |
| 36 | 731.33965 | 20.4412 | L710 |  |
| 37 | -291.19603 | 24.2439 | FK5 |  |
| 38 | -173.68634 | 0.7 | L710 |  |
| 39 | -10453.06716 | 28.2387 | FK5 |  |
| 40 | -304.21017 | 0.7 | L710 |  |
| 41 | -2954.65846 | 30.7877 | FK5 |  |
| 42 | -312.0366 | 7 | L710 |  |
| 43 | infinity | 0 | L710 | diaphragm |
| 44 | 1325.30512 | 52.2352 | FK5 |  |
| 45 | -282.76663 | 0.7 | L710 |  |
| 46 | 276.9651 | 52.6385 | FK5 |  |
| 47 | -1179.05517 | 25.2703 | L710 |  |
| 48 | -311.05526 | 10 | FK5 |  |
| 49 | -587.25843 | 10.5026 | L710 |  |
| 50 | -374.19522 | 15 | FK5 |  |
| 51 | -293.45628 | 0.7 | L710 |  |
| 52 | 198.19004 | 29.6167 | FK5 |  |
| 53 | 535.50347 | 0.7 | L710 |  |
| 54 | 132.82366 | 34.0368 | FK5 |  |
| 55 | 361.69797 | 12.8838 | L710 |  |
| 56 | 7006.77771 | 9.7505 | FK5 |  |
| 57 | 349.77435 | 1.0142 | L710 |  |
| 58 | 174.38688 | 38.8434 | FK5 |  |
| 59 | 55.37159 | 4.9107 | L710 |  |
| 60 | 55.08813 | 42.8799 | FK5 |  |
| 61 | 807.41351 | 1.9795 | L710 |  |
| 62 | infinity | 3 | FK5 |  |
| 63 | infinity | 12 | L710 |  |

FK5 is FK5 with the index 1.506235. L710 is air with the index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 20 | 10.137327 | 4.0139591E-08 | 1.1813452E-13 | 4.5259406E-17 | -2.9594696E-21 | 1.1174027E-24 | -6.2923814E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the diaphragm.
- The whole length from mask to wafer is 1000 mm, as printed.
- Two indices are misread by one digit in the text (1.505235 and .999922). The values of all other
  rows are used.
- The signs of the aspheric constants C4 and C2 are not printed as in Table 3, whose values for the
  same surface are used; the trace proves them.
- The reduction of four follows from the table.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: not printed for this table. The value of the other lenses of the patent is taken.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

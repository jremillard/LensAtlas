# Lithography lens for 248 nm, NA 0.85, 4 aspheric surfaces

- lens: US7154677B2/table-5
- source: US7154677B2
- example: Table 5, FIG. 9, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.85
- wavelength_um: 0.24838
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The beam has three wide
and two narrow places. It has 29 lenses, all of quartz glass. The aspheric surfaces sit where the
beam is narrow or where the lenses are small, because small aspheric surfaces are easier to make and
to test.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 248.38 nm, the wavelength of the patent: SiO2 1.50838.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 41.9853 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.605.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -265.92659 | 6 | SiO2 |  |
| 2 | 857.92226 | 5.9813 | air |  |
| 3 | -2654.6927 | 14.4343 | SiO2 |  |
| 4 | -244.6569 | 0.75 | air |  |
| 5 | 1038.40194 | 15.9955 | SiO2 |  |
| 6 | -333.95446 | 0.75 | air |  |
| 7 | 359.47552 | 18.5128 | SiO2 |  |
| 8 | -532.67816 | 0.75 | air |  |
| 9 | 213.38035 | 21.4562 | SiO2 |  |
| 10 | -1441.22634 | 0.75 | air | asphere |
| 11 | 261.90156 | 6.5306 | SiO2 |  |
| 12 | 115.92184 | 28.4856 | air |  |
| 13 | -267.2104 | 6 | SiO2 |  |
| 14 | 175.09702 | 23.2443 | air |  |
| 15 | -213.08557 | 6 | SiO2 |  |
| 16 | 199.61141 | 30.8791 | air |  |
| 17 | -158.73046 | 6.0337 | SiO2 |  |
| 18 | -1108.92217 | 10.9048 | air | asphere |
| 19 | -314.37706 | 20.6413 | SiO2 |  |
| 20 | -169.59197 | 0.8014 | air |  |
| 21 | -3239.97175 | 43.6396 | SiO2 |  |
| 22 | -168.44726 | 0.75 | air |  |
| 23 | 495.4191 | 48.8975 | SiO2 |  |
| 24 | -288.85737 | 0.75 | air |  |
| 25 | 153.24868 | 48.7613 | SiO2 |  |
| 26 | 920.32139 | 0.75 | air | asphere |
| 27 | 163.02602 | 15.711 | SiO2 |  |
| 28 | 124.9761 | 44.2664 | air |  |
| 29 | -422.99493 | 6 | SiO2 |  |
| 30 | 184.6062 | 31.4986 | air |  |
| 31 | -241.93022 | 6 | SiO2 |  |
| 32 | 168.30899 | 51.3978 | air |  |
| 33 | -117.4313 | 6.5332 | SiO2 |  |
| 34 | 2476.47953 | 21.4666 | air |  |
| 35 | -311.36041 | 15.2223 | SiO2 |  |
| 36 | -221.58556 | 0.75 | air |  |
| 37 | -934.37047 | 37.6761 | SiO2 |  |
| 38 | -216.75809 | 0.75 | air |  |
| 39 | 3623.94786 | 39.6266 | SiO2 |  |
| 40 | -370.69232 | 1.1289 | air |  |
| 41 | 1209.82944 | 39.1543 | SiO2 |  |
| 42 | -613.71745 | 0 | air |  |
| 43 | infinity | 0.75 | air |  |
| 44 | infinity | 0 | air | diaphragm |
| 45 | 709.88915 | 36.2662 | SiO2 |  |
| 46 | -1035.75796 | 0.75 | air |  |
| 47 | 313.44889 | 58.8 | SiO2 |  |
| 48 | -1046.56219 | 28.7484 | air |  |
| 49 | -328.6779 | 15 | SiO2 |  |
| 50 | -1283.32936 | 14.7084 | air |  |
| 51 | -540.24577 | 23.9839 | SiO2 |  |
| 52 | -305.19883 | 0.751 | air |  |
| 53 | 152.28321 | 42.3546 | SiO2 |  |
| 54 | 384.50964 | 0.7531 | air |  |
| 55 | 124.66784 | 31.8554 | SiO2 |  |
| 56 | 279.60513 | 16.6796 | air |  |
| 57 | -28987.53974 | 7.4387 | SiO2 | asphere |
| 58 | 316.02224 | 0.8631 | air |  |
| 59 | 180.51161 | 54.1269 | SiO2 |  |
| 60 | 1341.25511 | 15 | air |  |
| 61 | infinity | 0.0001 | air |  |

SiO2 is fused silica with the index 1.50838.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 10 | 270.12883 | -4.8014089E-08 | 3.007583E-12 | 3.4922943E-17 | 2.6946301E-20 | -5.8250631E-24 | 6.8991391E-28 |
| 18 | -4.1249481 | -3.8239182E-09 | -1.4976009E-12 | -2.5206193E-17 | -7.8282128E-21 | 1.30178E-24 | -1.4205614E-28 |
| 26 | 2.632011 | 2.7448935E-09 | -1.8100074E-13 | 5.8696756E-18 | -5.8955753E-22 | 1.6526308E-26 | -2.5708759E-31 |
| 57 | 96865.859 | -4.2411179E-09 | 1.2306068E-13 | 6.9229786E-18 | 8.0135737E-21 | -1.402254E-24 | 7.9827308E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | 0.0001 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two aspheric constants are corrected. For surface 26 the patent prints EX = 0.26320110E+1; the
  negative sign is used. For surface 18 it prints C3 = -0.25206193E-18; E-16 is used. With the
  printed numbers the path difference on the axis is 12 waves, with the corrected ones 0.1.
- The mark of an aspheric surface is missing in the table for the fourth set of constants. Surface
  57, in front of the next to last lens, is taken, as in Table 6; only there the constants fit.
- The table starts at a plane between the mask and the first lens. The distance from the mask to it
  is not printed; 32 mm is taken, as in the other tables for this wavelength, and the image then
  falls on the wafer with a reduction of four. The whole length is 1076.4 mm.
- The index of the glass is not printed. The usual values for this wavelength are used, and they
  give the right image.
- A gas is not named in this table, so air is taken.
- Aperture: the numerical aperture 0.85 at the image is printed. The one at the object is this times
  the magnification.
- Field: the printed diagonal of the image field is 27.21 mm. This is half of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

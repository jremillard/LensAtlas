# Lens with mirror for 157 nm wafer scanners, NA 0.65, embodiment 4

- lens: US6707616B1/embodiment-4
- source: US6707616B1
- example: Embodiment 4, Table 4, in text.md
- type: lithography lens
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1576
- reading: AI

## Description

A projection lens by Nikon that copies the mask onto the wafer four times smaller, with the light of
a fluorine laser. The light passes three lenses and a concave mirror. Two of the lenses are close to
the mask and one is close to the mirror, and most of them are passed again on the way back. Two flat
mirrors turn the light to seven more lenses, which make the reduced picture on the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 157.6 nm, the only one of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 22.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 16.4.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.56 | P1 |
| 2 | sphere | infinity | 18 | air |  |
| 3 | even asphere | -372.4839 | 19.2 | 1.56 | L1 |
| 4 | sphere | 2824.40505 | 107.691386 | air |  |
| 5 | sphere | 441.56209 | 38 | 1.56 | L2 |
| 6 | even asphere | -467.54839 | 632.035292 | air |  |
| 7 | even asphere | -181.16467 | 24 | 1.56 | L3 |
| 8 | sphere | -2171.42736 | 34.435069 | air |  |
| 9 | sphere | -295.94748 | -34.435069 | mirror | mirror M1 |
| 10 | sphere | -2171.42736 | -24 | 1.56 | L3 |
| 11 | even asphere | -181.16467 | -632.035292 | air |  |
| 12 | even asphere | -467.54839 | -38 | 1.56 | L2 |
| 13 | sphere | 441.56209 | -8.6 | air |  |
| 14 | sphere | infinity | 410 | mirror | mirror M2 |
| 15 | sphere | infinity | -96.164001 | mirror | mirror M3 |
| 16 | even asphere | -248.89382 | -40 | 1.56 | L4 |
| 17 | sphere | -270.80367 | -211.283468 | air |  |
| 18 | sphere | -1633.27164 | -50 | 1.56 | L5 |
| 19 | even asphere | 439.76407 | -84.131385 | air |  |
| 20 | sphere | -187.72487 | -42 | 1.56 | L6 |
| 21 | even asphere | -508.63497 | -38.738249 | air |  |
| 22 | sphere | infinity | -19.402019 | air | stop |
| 23 | sphere | -312.4216 | -30 | 1.56 | L7 |
| 24 | sphere | -545.38881 | -68.496963 | air |  |
| 25 | sphere | -133.13377 | -40 | 1.56 | L8 |
| 26 | even asphere | -678.53406 | -2.925194 | air |  |
| 27 | sphere | -186.0022 | -35 | 1.56 | L9 |
| 28 | sphere | -305.2879 | -0.1 | air |  |
| 29 | sphere | -145.48941 | -46.223784 | 1.56 | L10 |
| 30 | even asphere | 4767.12784 | -6 | air |  |
| 31 | sphere | infinity |  |  | image |

All lenses are of calcium fluoride. The number is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.40343E-09 | 2.56808E-13 | 2.90465E-18 | -4.27034E-23 |
| 6 | 0 | 6.22527E-09 | 6.49449E-14 | -5.06658E-19 | 3.5749E-25 |
| 7 | 0 | 9.43076E-09 | 2.56514E-13 | 3.03718E-18 | 2.42059E-22 |
| 11 | 0 | 9.43076E-09 | 2.56514E-13 | 3.03718E-18 | 2.42059E-22 |
| 12 | 0 | 6.22527E-09 | 6.49449E-14 | -5.06658E-19 | 3.5749E-25 |
| 16 | 0 | 6.09993E-09 | 7.65145E-14 | 8.40211E-19 | 1.38482E-23 |
| 19 | 0 | 4.81334E-09 | 2.66384E-14 | -1.49214E-18 | 2.65666E-23 |
| 21 | 0 | -2.70625E-08 | -1.30088E-13 | 1.21888E-19 | -4.49102E-22 |
| 26 | 0 | -4.63518E-09 | -3.81221E-13 | 1.50702E-17 | -4.89031E-22 |
| 30 | 0 | -1.95812E-07 | 2.41786E-11 | -2.01056E-14 | 1.42658E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0001 | printed | table |
| image | image distance from the last surface |  | -6 | mm | 0.005 | printed | table, distance to the wafer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent office mixes up 3 and 8 in many numbers and has lost minus signs of
  exponents (10^13 instead of 10^-13). Lens group and mirror are passed twice, so many numbers are
  printed twice and show which one is right. The minus signs of the exponents were put back.
- Surface 2: the text has thickness 8, right is 18. Surface 8: 34.485069 (surface 9 too), right is
  34.435069. Surface 27: -85, right is -35. With them image distance (-5.99993, printed -6) and
  magnification (0.250000) fit.
- Surface 26: radius printed as 678.53406, in the table of aspheres as -678.53406. The second fits.
- Asphere of surface 16: A10 is printed as 0.188482 x 10^-22, right is 0.138482; A6 is printed with
  10^-18, right is 10^-13. Asphere of surface 21: A10 is printed as -0.440102 x 10^-21, right is
  -0.449102. With both the path difference falls from 0.3 to 0.016 waves on the axis.
- Lost minus signs were put back: thickness of surfaces 15 and 26, radius of surfaces 7 and 20.
- The flat mirrors stand at 45 degrees in the real lens. They are written here as mirrors square to
  the axis, as in the table.
- Path difference with these numbers: 0.016 waves rms on the axis, 0.029 at 10.5 mm and 0.11 at 17.5
  mm image height.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives an exposed area of 25 x 6.6 mm on the wafer whose near edge is 4 mm away
  from the axis. Its corners are 16.4 mm away from the axis. The table is sharp up to 17.5 mm.

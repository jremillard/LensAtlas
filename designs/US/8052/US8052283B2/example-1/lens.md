# Oblique projection system with two mirrors, 125.3 times

- lens: US8052283B2/example-1
- source: US8052283B2
- example: Example 1, construction data in text.md
- type: projection lens, mirrors and lenses
- elements: 8
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.77 in y, 4.64 in x at the display
- magnification: 125.3
- wavelength_um: 0.5876
- reading: AI

## Description

Projection optics for a very thin rear projection set. A lens group, a concave and a convex mirror
throw the picture of a small display obliquely onto the screen. A real picture lies between the
lenses and the concave mirror. Two lens faces and both mirrors are freeform. By Konica Minolta Opto,
Inc., from the patent "Oblique projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and directions that the patent gives for every surface in one
  common frame.
- The y axis is the Y axis of the patent, the x axis its Z axis. A radius is positive if its center
  lies on the far side as seen from the display, also for the mirror that the light meets on its way
  back.

## System

- Object at a distance of 1.11 from surface 1.
- Stop: surface 4.
- Aperture: 8.94428 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, 0), (0, -2.9187), (0, 2.9187), (5.1867, -2.9187),
  (5.1867, 2.9187).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.05 | 1.51161 / 64.84 | cover glass |
| 2 | sphere | infinity | 37.84 | air | cover glass |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -10 | air | virtual stop |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | infinity | 2 | 1.59232 / 61.25 | element 1, asphere |
| 7 | sphere | infinity | 2.23738 | air |  |
| 8 | sphere | -39.5513 | 3 | 1.72475 / 50.34 | element 2 |
| 9 | sphere | 20.5236 | 0.01 | 1.55388 / 47 | cemented |
| 10 | sphere | 20.5236 | 5.32174 | 1.62124 / 63.33 | element 3 |
| 11 | sphere | -21.6501 | 0.5 | air |  |
| 12 | sphere | 76.3369 | 3.19836 | 1.62124 / 63.33 | element 4 |
| 13 | sphere | -13.9104 | 0.01 | 1.55388 / 47 | cemented |
| 14 | sphere | -13.9104 | 1.5 | 1.72475 / 50.34 | element 5 |
| 15 | sphere | 209.2654 | 1.93771 | air |  |
| 16 | sphere | 148.7168 | 3.20241 | 1.49902 / 81.61 | element 6 |
| 17 | sphere | -18.9665 | 9.0824 | air |  |
| 18 | sphere | infinity | 3 | 1.49553 / 57.49 | element 7 |
| 19 | XY polynomial | infinity | 62.95109 | air | element 7, freeform |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 3.11717 | 1.49553 / 57.49 | element 8 |
| 22 | XY polynomial | infinity | 75.7739115 | air | element 8, freeform |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | -75.1452 | -131.9288659 | mirror | concave mirror, freeform |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | -172.2966 | 415.6640917 | mirror | convex mirror, freeform |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.97900468E-05 | -1.850875E-07 | 4.69893183E-09 | -1.04646183E-10 | 8.7760562E-13 |

| term | surface 19 | surface 22 | surface 24 | surface 26 |
|---|---|---|---|---|
| K | 0 | 0 | -1.91144641 | -47.2 |
| x^0 y^2 | 0.00790492 | 0.001452132 | -3.31158077E-04 | -0.00421745 |
| x^0 y^3 | 1.71581201E-05 | -2.44576764E-05 | -1.43996861E-05 | -3.01382931E-05 |
| x^0 y^4 | 7.06471237E-06 | -4.35846383E-06 | 3.08895607E-09 | 2.72735675E-06 |
| x^0 y^5 | 1.22459091E-07 | 3.32652901E-07 | 2.74516222E-09 | -7.02885762E-08 |
| x^0 y^6 | 1.30806293E-08 | -6.62970197E-09 | -5.65268871E-12 | 1.07988799E-09 |
| x^0 y^7 | -2.70078492E-09 | -5.7819977E-09 | -3.77675242E-14 | 7.61112608E-12 |
| x^0 y^8 | -3.87665517E-10 | 3.83633155E-10 | -6.17440789E-14 | -7.34085412E-13 |
| x^0 y^9 | -1.1365378E-11 | 3.51017139E-11 | -3.12639409E-15 | 1.23261654E-14 |
| x^0 y^10 | 3.29674242E-13 | -2.99031928E-12 | -3.78603686E-17 | -6.89079026E-17 |
| x^2 y^0 | 0.007566979 | 9.79140752E-04 | -4.83922941E-04 | -0.003751639 |
| x^2 y^1 | 2.07934573E-05 | -3.54661835E-05 | -1.54278305E-05 | -1.72608982E-05 |
| x^2 y^2 | 1.71057708E-05 | -5.26226227E-06 | 1.80856153E-07 | 1.60053072E-06 |
| x^2 y^3 | 9.32E-07 | 7.79663144E-08 | 1.68772328E-08 | 4.84165151E-08 |
| x^2 y^4 | 1.11552937E-07 | -5.08186685E-09 | -3.71849724E-11 | -2.14890004E-09 |
| x^2 y^5 | -1.69437905E-08 | -4.4397593E-10 | -2.15845735E-11 | 1.32432523E-13 |
| x^2 y^6 | -5.21657438E-09 | -2.64215932E-11 | -7.32985279E-13 | 1.02063408E-12 |
| x^2 y^7 | -5.22777196E-10 | 1.03044591E-11 | -1.03239352E-14 | -1.70936708E-14 |
| x^2 y^8 | -2.08050522E-11 | -1.05879734E-13 | -3.33051826E-17 | 8.97101157E-17 |
| x^4 y^0 | 7.33784084E-06 | -6.18427965E-08 | -1.01268722E-07 | 1.12710371E-06 |
| x^4 y^1 | -4.3121493E-07 | 7.24278873E-08 | -1.12618656E-08 | 3.54996844E-09 |
| x^4 y^2 | -1.49752749E-07 | 3.51391929E-08 | -1.27541732E-09 | -1.11583331E-09 |
| x^4 y^3 | -2.02344816E-08 | 4.08702945E-09 | -6.56287263E-11 | 9.12416039E-12 |
| x^4 y^4 | -5.27294594E-11 | 8.27657843E-11 | -1.92775063E-12 | 4.45149581E-13 |
| x^4 y^5 | 4.14057721E-10 | -3.00402738E-11 | -3.11284379E-14 | -9.89712703E-15 |
| x^4 y^6 | 3.86912658E-11 | -8.16349819E-14 | -2.95375035E-16 | 6.04363618E-17 |
| x^6 y^0 | 6.52951848E-09 | -4.96085174E-09 | 7.10707348E-11 | -3.99631793E-10 |
| x^6 y^1 | 1.94108584E-08 | 8.56345291E-10 | 1.71144575E-11 | 2.58970012E-12 |
| x^6 y^2 | 4.47533689E-09 | -4.24438971E-10 | 1.26628123E-12 | 2.2860314E-13 |
| x^6 y^3 | -1.47354409E-10 | -2.43716288E-11 | 4.4704237E-14 | -4.99289565E-15 |
| x^6 y^4 | -3.79470644E-11 | 1.59362398E-12 | 7.82740057E-16 | 3.47169066E-17 |
| x^8 y^0 | -1.64278048E-10 | 3.13981261E-11 | -2.62760487E-14 | 9.18214273E-14 |
| x^8 y^1 | -2.66385487E-10 | -2.51946511E-12 | -7.05850999E-15 | -8.74867099E-16 |
| x^8 y^2 | -5.64746555E-11 | 1.45755626E-12 | -2.70126504E-16 | -1.54906535E-18 |
| x^10 y^0 | 3.7931607E-12 | -1.45933979E-13 | -1.79964469E-17 | -9.05133905E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -9.97312 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0.65417 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -16.50202 | 31.746001 | 0 | 0 | decenter first |
| 23 | 0 | 40.297599 | -18.516396 | 0 | 0 | decenter first |
| 25 | 0 | 6.811712 | 6.7809247 | 0 | 0 | decenter first |
| 27 | 0 | 443.96231 | 0.7808795 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height y of the picture on the screen | middle of the stop, object point (0, 2.9187) | 365.7 | mm | 1.5 | printed | magnification in the text times the half height of the display |
| x | width x of the picture on the screen | middle of the stop, object point (5.1867, 0) | 649.9 | mm | 1.5 | printed | magnification in the text times the half width of the display |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two numbers are lost in the patent and were found by calculation. The conic parameter of the
  convex mirror is not printed; K = -47.20 (epsilon = -46.20). In the freeform face of element 7 the
  term x² y³ is missing in the row of the terms; it is 9.32E-07. With these two numbers the pictures
  of ten points all over the display lie within 0.7 mm of the places for the printed magnification
  of 125.3, and the spots are 0.1 to 0.2 mm (rms). Without them the upper part of the picture is
  distorted by 850 mm.
- The patent gives the stop as a virtual one, as seen from the display: a circle with a radius of
  4.47214 at its surface 3, which is surface 4 here. From there the light goes back to element 1.
- In the freeform terms of the convex mirror the patent prints G(33,2), G(36,2) and G(37,2). They
  are the terms with the powers 3, 6 and 7.
- The display is 5.8374 high (y) and 10.3734 wide (x), its middle is the origin.
- The table was read by an AI from the text of the patent and traced before it was taken.

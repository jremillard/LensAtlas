# Lithography lens for the mercury i line, NA 0.75, 4 aspheric surfaces

- lens: US6806942B2/table-8
- source: US6806942B2
- example: Table 8, FIG. 9, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: FK5, LLF1, LF5, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.3655
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. It works with the light
of a mercury lamp at 365.5 nm and is corrected for a wide band around it. The beam has three wide
and two narrow places. 26 lenses and 2 flat plates. The glasses near the wafer are ones that do not
get darker in strong ultraviolet light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 365.5 nm, the wavelength of the patent: FK5 1.50393369, LLF1 1.57916392 and LF5
  1.61906768. The gas between the lenses has an index of its own in the table: L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium L710.
- Stop: surface 40.
- Numerical aperture at the object 0.1875.
- Field: object heights up to 58.14.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | L710 |  |
| 2 | 282.192219894 | 27.457052176 | FK5 | asphere |
| 3 | -241.38121517 | 1.13694939 | L710 |  |
| 4 | 405.519556468 | 28.572155428 | FK5 |  |
| 5 | -162.327564008 | 8.858286438 | L710 |  |
| 6 | -179.515682 | 7 | FK5 | asphere |
| 7 | 118.671268436 | 26.564134389 | L710 |  |
| 8 | -134.683121024 | 7 | FK5 |  |
| 9 | 148.266383499 | 28.70206113 | L710 |  |
| 10 | -174.097992291 | 7 | FK5 |  |
| 11 | 485.623450869 | 14.345038406 | L710 | asphere |
| 12 | -687.547260677 | 23.501456012 | FK5 |  |
| 13 | -174.368626089 | 0.75 | L710 |  |
| 14 | 5893.679253667 | 36.091386395 | FK5 |  |
| 15 | -205.521224318 | 0.75 | L710 |  |
| 16 | 568.218064064 | 38.110079014 | FK5 |  |
| 17 | -354.923718901 | 0.75 | L710 |  |
| 18 | 280.594221879 | 37.712148355 | FK5 |  |
| 19 | -1057.381915182 | 0.75 | L710 |  |
| 20 | 147.033621246 | 46.010425948 | FK5 |  |
| 21 | -11345.940350233 | 0.75 | L710 | asphere |
| 22 | 200.357918671 | 12.478706933 | FK5 |  |
| 23 | 97.768502374 | 33.133326081 | L710 |  |
| 24 | -701.580361435 | 7 | LLF1 |  |
| 25 | 144.978610318 | 26.14703719 | L710 |  |
| 26 | -181.559790041 | 7 | LLF1 |  |
| 27 | 266.979189364 | 30.790963476 | L710 |  |
| 28 | -101.856287378 | 7 | LLF1 |  |
| 29 | -762.628295888 | 3.854117064 | L710 |  |
| 30 | -416.729125431 | 7 | FK5 |  |
| 31 | 574.980608014 | 8.088102241 | L710 |  |
| 32 | -3312.164163035 | 34.055164886 | FK5 |  |
| 33 | -160.925893173 | 0.75 | L710 |  |
| 34 | -2523.893889452 | 29.749231922 | FK5 |  |
| 35 | -236.956196188 | 0.75 | L710 |  |
| 36 | 1275.048030565 | 48.695032094 | FK5 |  |
| 37 | -201.292310046 | 0.75 | L710 |  |
| 38 | -212.25599397 | 12 | LF5 |  |
| 39 | -415.796881796 | 12.6 | L710 |  |
| 40 | infinity | -5 | L710 | diaphragm |
| 41 | 600.920761675 | 32.924992407 | FK5 |  |
| 42 | -631.51398014 | 0.75 | L710 |  |
| 43 | 336.754523305 | 56.047480672 | FK5 |  |
| 44 | -333.20155928 | 0.75 | L710 |  |
| 45 | -338.496328889 | 12 | LF5 |  |
| 46 | 2065.431059856 | 0.75 | L710 |  |
| 47 | 442.741290839 | 10 | LF5 |  |
| 48 | 166.804899968 | 3.042467082 | L710 |  |
| 49 | 171.848735171 | 59.085369437 | FK5 |  |
| 50 | -933.935513869 | 0.75 | L710 |  |
| 51 | 169.262017611 | 29.393250487 | FK5 |  |
| 52 | 493.337795039 | 0.75 | L710 |  |
| 53 | 115.491172564 | 40.249706496 | FK5 |  |
| 54 | 983.978746971 | 4.288688991 | L710 |  |
| 55 | infinity | 44.815189458 | FK5 |  |
| 56 | infinity | 3 | L710 |  |
| 57 | infinity | 40 | FK5 |  |
| 58 | infinity | 10 | L710 |  |

FK5 is FK5 with the index 1.50393369; LLF1 is LLF1 with the index 1.57916392; LF5 is LF5 with the
index 1.61906768. L710 is air with the index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.37042284E-09 | -1.34042308E-11 | -2.93763572E-16 | 4.67776977E-20 | -3.20938884E-24 | 6.45491231E-28 |
| 6 | 0 | 1.89997373E-07 | 5.44778562E-12 | 4.54051764E-16 | -1.82924121E-20 | 1.16522467E-23 | -2.06950311E-27 |
| 11 | 0 | -6.63292769E-08 | 0 | 8.79403482E-17 | -2.95855443E-20 | 3.73744864E-24 | -3.39583572E-28 |
| 21 | 0 | 4.06377005E-08 | -1.49057229E-12 | 7.25253894E-17 | -5.17120726E-21 | 3.0566824E-25 | -8.62404836E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the term C4 (A10) of the aspheric surface 6 is printed as 1.82924121e-20.
  -1.82924121e-20 is used. Light from the edge of the field shows it: as printed the blur in the
  image is 17 micrometers there, with this value below 0.1 micrometer.
- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The numerical aperture is not printed for this table. 0.75 fits the printed half diameters of the
  lenses, and the text prefers more than 0.65.
- Two row numbers in the text are misread (87 for 7 and 88 for 8).
- Aperture: the numerical aperture at the object is the one at the image times the magnification.
- Field: the printed half diameter of the object plane.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.

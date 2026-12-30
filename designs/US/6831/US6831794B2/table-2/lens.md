# Lithography lens for 193 nm, NA 0.76

- lens: US6831794B2/table-2
- source: US6831794B2
- example: Table 2, in text.md
- type: lithography, lenses
- elements: 64
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.76
- wavelength_um: 0.193304
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Objective with at least one aspheric lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium 0.99998200.
- Stop: surface 44.
- Numerical aperture at the object 0.19.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14.179159189 | 0.99998200 |  |
| 2 | -164.408664394 | 6.5 | 1.56028900 |  |
| 3 | 477.741339202 | 7.790005801 | 0.99971200 |  |
| 4 | 2371.28418156 | 17.748516367 | 1.56028900 |  |
| 5 | -223.822058173 | 0.7 | 0.99971200 |  |
| 6 | 1195.174516496 | 16.90881388 | 1.56028900 |  |
| 7 | -310.69022053 | 0.7 | 0.99971200 |  |
| 8 | 485.562118998 | 17.669364706 | 1.56028900 |  |
| 9 | -493.961769975 | 0.7 | 0.99971200 |  |
| 10 | 283.324079929 | 21.403504698 | 1.56028900 |  |
| 11 | -575.651259941 | 0.7 | 0.99971200 |  |
| 12 | 219.789049573 | 25.46777964 | 1.56028900 |  |
| 13 | 103.024318785 | 22.99637241 | 0.99971200 |  |
| 14 | -1410.580832137 | 6.3 | 1.56028900 |  |
| 15 | 138.332121536 | 22.459549851 | 0.99971200 |  |
| 16 | -258.063359303 | 6.3 | 1.56028900 |  |
| 17 | 211.15040884 | 4.720624389 | 0.99971200 |  |
| 18 | 285.055583047 | 10 | 1.56028900 |  |
| 19 | 341.327971403 | 25.082030664 | 0.99971200 |  |
| 20 | -155.970649922 | 8.215676832 | 1.56028900 |  |
| 21 | -343.1128770772 | 13.915549894 | 0.99971200 | asphere |
| 22 | -239.610088127 | 17.154283278 | 1.50143600 |  |
| 23 | -158.430656481 | 0.7 | 0.99971200 |  |
| 24 | 2921.942532737 | 36.745821475 | 1.56028900 |  |
| 25 | -199.180375968 | 0.7 | 0.99971200 |  |
| 26 | 581.258911671 | 38.708808511 | 1.56028900 |  |
| 27 | -317.375895135 | 0.7 | 0.99971200 |  |
| 28 | 166.49353093 | 41.501871919 | 1.56028900 |  |
| 29 | infinity | 4.685571876 | 0.99971200 |  |
| 30 | 189.438503324 | 15 | 1.56028900 |  |
| 31 | 129.565379485 | 27.721937943 | 0.99971200 |  |
| 32 | -827.55267449 | 6.3 | 1.56028900 |  |
| 33 | 193.630934593 | 25.802720751 | 0.99971200 |  |
| 34 | -188.509323766 | 6.3 | 1.56028900 |  |
| 35 | 190.247434306 | 36.481919216 | 0.99971200 |  |
| 36 | -110.07258807 | 6.3 | 1.56028900 |  |
| 37 | 827.067219258 | 19.846860784 | 0.99971200 |  |
| 38 | -240.277331422 | 13.611987588 | 1.56028900 |  |
| 39 | -184.012276263 | 0.7 | 0.99971200 |  |
| 40 | -8088.819259729 | 34.993850995 | 1.50143600 |  |
| 41 | -208.055465305 | 0.7 | 0.99971200 |  |
| 42 | 1182.181885936 | 40.46287705 | 1.50143600 |  |
| 43 | -275.059004135 | 0 | 0.99971200 |  |
| 44 | infinity | 4.499 | 0.99971200 | stop |
| 45 | 1047.795255328 | 31.392914078 | 1.50143600 |  |
| 46 | -395.614261534 | 0.7 | 0.99971200 |  |
| 47 | 284.811208676 | 40.095643635 | 1.50143600 |  |
| 48 | -822.04009705 | 25.55929668 | 0.99971200 |  |
| 49 | -230.468653441 | 12 | 1.56028900 |  |
| 50 | -1740.772555558 | 16.496567642 | 0.99971200 |  |
| 51 | -384.661514825 | 35.655800394 | 1.56028900 |  |
| 52 | -216.196472563 | 0.7 | 0.99971200 |  |
| 53 | 166.072770698 | 31.752863257 | 1.56028900 |  |
| 54 | 515.781794736 | 0.7 | 0.99971200 |  |
| 55 | 136.216120952 | 28.320295414 | 1.56028900 |  |
| 56 | 324.185504117 | 12.445936974 | 0.99971200 |  |
| 57 | 2205.751425211 | 12 | 1.56028900 |  |
| 58 | 315.974328907 | 0.7 | 0.99971200 |  |
| 59 | 128.655046396 | 35.172368748 | 1.56028900 |  |
| 60 | 57.302742004 | 1.258423244 | 0.99971200 |  |
| 61 | 54.304405296 | 34.782435109 | 1.50143600 |  |
| 62 | 328.210777698 | 3.19199512 | 0.99971200 |  |
| 63 | infinity | 3 | 1.56028900 |  |
| 64 | infinity | 12 | 0.99998200 |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 21 | 0 | 8.684296366875E-09 | -1.520524175015E-12 | -7.002678669111E-18 | -2.811571385649E-20 | 4.175174287859E-24 | -3.700951778433E-28 | -1.231615730153E-41 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.76. The one at the object is
  calculated with the magnification.
- Field: a slit of 8 x 26 mm at the image.
- Gas: the table gives the gases between the lenses (air and helium) with their own indexes, a
  little below 1.
- Asphere: the patent describes the aspheric surface with Zernike constants. They are rewritten here
  as powers of the distance from the axis, and the part with the square is in the radius.
- With NA 0.76 the path difference on the axis is 0.079 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.

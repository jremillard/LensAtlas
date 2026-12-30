# US6008884A, example 5: lens for printing chips with ultraviolet light, NA 0.75

- lens: US6008884A/example-5
- source: US6008884A
- example: Working example 5, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.2484
- reading: AI

## Description

A lens for wafer exposure at 248.4 nm that reduces a mask 4 times. All 29 lenses are of fused silica
and 6 surfaces are aspheric. The numerical aperture on the wafer is 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -468.07699 | 18 | 1.50839 |  |
| 2 | 250.12651 | 3.380259 | air |  |
| 3 | 300.99856 | 25.794382 | 1.50839 | asphere |
| 4 | -362.12163 | 0.5 | air |  |
| 5 | 400.86991 | 22.811466 | 1.50839 |  |
| 6 | -450.23466 | 0.5 | air |  |
| 7 | 268.972 | 22.038806 | 1.50839 |  |
| 8 | -1313.26659 | 0.5 | air |  |
| 9 | 197.05591 | 29.172376 | 1.50839 |  |
| 10 | 124.31498 | 17.663331 | air |  |
| 11 | 407.81022 | 13 | 1.50839 |  |
| 12 | 161.89912 | 19.175412 | air |  |
| 13 | -566.17721 | 13 | 1.50839 |  |
| 14 | 197.3762 | 21.758555 | air |  |
| 15 | -263.68269 | 13 | 1.50839 |  |
| 16 | 429.32073 | 31.288348 | air | asphere |
| 17 | -131.12939 | 13.039244 | 1.50839 |  |
| 18 | -917.99488 | 12.43712 | air |  |
| 19 | -413.92024 | 25.461495 | 1.50839 |  |
| 20 | -189.63472 | 1.144736 | air |  |
| 21 | -1419.86877 | 33.734236 | 1.50839 |  |
| 22 | -253.10206 | 0.5 | air |  |
| 23 | -17379.50305 | 39.118922 | 1.50839 |  |
| 24 | -300 | 0.5 | air |  |
| 25 | 585.23935 | 39.230416 | 1.50839 |  |
| 26 | -622.70279 | 0.5 | air |  |
| 27 | 352.49897 | 38.565268 | 1.50839 |  |
| 28 | -2181.80512 | 2.424434 | air |  |
| 29 | 208.28348 | 35.119714 | 1.50839 |  |
| 30 | 683.31272 | 18.431385 | air | asphere |
| 31 | 1260.29479 | 14.211733 | 1.50839 |  |
| 32 | 150.00119 | 32.620701 | air |  |
| 33 | -2376.89219 | 13.177083 | 1.50839 |  |
| 34 | 154.81553 | 45.778399 | air | asphere |
| 35 | -157.58025 | 13.177083 | 1.50839 |  |
| 36 | -865.39866 | 27.070384 | air |  |
| 37 | -153.61567 | 20.81965 | 1.50839 |  |
| 38 | -64924.10051 | 16.788651 | air |  |
| 39 | -712.18966 | 25.875 | 1.50839 | asphere |
| 40 | -206.41949 | 2.097883 | air |  |
| 41 | infinity | 12.65 | air | stop |
| 42 | 3973.02616 | 41.592649 | 1.50839 |  |
| 43 | -299.72179 | 0.5 | air |  |
| 44 | 447.61811 | 49.37387 | 1.50839 |  |
| 45 | -450.53837 | 19.003149 | air |  |
| 46 | -279.78056 | 21.961806 | 1.50839 |  |
| 47 | -404.06473 | 6.780768 | air |  |
| 48 | 379.72454 | 33.386064 | 1.50839 |  |
| 49 | 2500 | 4.14246 | air |  |
| 50 | 283.16075 | 35.076227 | 1.50839 |  |
| 51 | 1489.01547 | 0.5 | air |  |
| 52 | 164.8865 | 35.591626 | 1.50839 |  |
| 53 | 339.88457 | 0.5 | air |  |
| 54 | 144.51257 | 30.264029 | 1.50839 |  |
| 55 | 294.74328 | 9.221153 | air |  |
| 56 | 550 | 13 | 1.50839 | asphere |
| 57 | 92.59167 | 25.876306 | air |  |
| 58 | 90.49578 | 63.008413 | 1.50839 |  |
| 59 | 487.58159 | 14.165006 | air |  |

Materials are the index alone. The patent does not name the glass; the index is that of fused
silica.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.188206 | 6.16724E-09 | -2.61943E-13 | 1.17836E-17 | -2.76255E-21 | 4.21652E-25 | -5.26812E-29 | 4.15909E-33 |
| 16 | -1.301521 | -4.65204E-10 | -6.29003E-13 | -1.6626E-17 | 1.21986E-21 | 0 | 0 | 0 |
| 30 | -0.350261 | -1.49448E-10 | 9.99815E-15 | 6.78281E-19 | -6.19666E-23 | 1.52611E-27 | 0 | 0 |
| 34 | 0.14529 | -6.72935E-09 | -6.38504E-13 | -3.69923E-17 | 3.82079E-22 | 0 | 0 | 0 |
| 39 | 2.321086 | -1.16397E-09 | 1.07347E-14 | -1.24164E-18 | 1.19458E-22 | -1.85166E-27 | -1.63469E-31 | 5.19016E-36 |
| 56 | -0.669816 | -5.31655E-10 | 3.31972E-14 | -4.71706E-18 | 3.47702E-22 | -1.01574E-26 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | table |
| bf | distance from the last surface to the image |  | 14.165006 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the radius of surface 29 is printed as 203.28348. With 208.28348 the paraxial image lies
  at the printed 14.165006 within 0.0001 mm, the magnification is 0.250000 and all light on the axis
  meets within 0.0006 mm. No other changed digit does that.
- Length from object to image: printed 1200 mm, sum of the table 1200.000 mm.
- The patent prints the numerical aperture at the image, 0.75. The one at the object is this times
  the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
